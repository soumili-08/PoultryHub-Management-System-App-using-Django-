from django.shortcuts import render, redirect
from .models import Product
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages



def home(request):
    return render(request, 'home.html')

def products(request):
    return render(request, 'products.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def products(request):
    all_products = Product.objects.all()  # fetch all products from DB
    return render(request, 'products.html', {'products': all_products})

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully! Please login.")
        return redirect('login')

    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome, {user.username}!")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login')

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    messages.success(request, "You have logged out successfully.")
    return redirect('home')

# accounts/views.py (add these imports)
import os, json, numpy as np
from django.conf import settings
from .forms import DiseaseDetectionForm
from .vaccine_map import VACCINE_MAP

# ==== Load Model + Classes ====
MODEL_DIR = os.path.join(settings.BASE_DIR, 'saved_models', 'poultry_detector')
MODEL_PATH = os.path.join(MODEL_DIR, 'poultry_detector.keras')
CLASSES_PATH = os.path.join(MODEL_DIR, 'classes.json')

tf_model = None
CLASSES = None

try:
    import tensorflow as tf
    tf_model = tf.keras.models.load_model(MODEL_PATH)
    with open(CLASSES_PATH, 'r') as f:
        CLASSES = json.load(f)
    print("✔ Model and classes loaded successfully")
except Exception as e:
    print("❌ Model load failed:", e)


# ==== Disease Detection View ====
def detect_disease(request):
    form = DiseaseDetectionForm()
    result = None

    if request.method == 'POST':
        form = DiseaseDetectionForm(request.POST, request.FILES)
        if form.is_valid():
            img_file = form.cleaned_data['image']

            # Save temporary uploaded file
            tmp_dir = os.path.join(settings.MEDIA_ROOT, 'tmp')
            os.makedirs(tmp_dir, exist_ok=True)
            tmp_path = os.path.join(tmp_dir, img_file.name)

            with open(tmp_path, 'wb+') as f:
                for chunk in img_file.chunks():
                    f.write(chunk)

            # ==== Prediction ====
            if tf_model is not None and CLASSES is not None:
                from tensorflow.keras.preprocessing import image

                img = image.load_img(tmp_path, target_size=(224, 224))
                arr = image.img_to_array(img)
                arr = np.expand_dims(arr, axis=0)
                arr = tf.keras.applications.mobilenet_v2.preprocess_input(arr)

                preds = tf_model.predict(arr)[0]
                idx = int(np.argmax(preds))
                label = CLASSES[idx]
                confidence = float(preds[idx]) * 100

                vaccine_info = VACCINE_MAP.get(label, {"vaccine": "Consult vet", "advice": ""})

                result = {
                    'label': label,
                    'confidence': round(confidence, 2),
                    'vaccine': vaccine_info['vaccine'],
                    'advice': vaccine_info['advice'],
                    'image_url': settings.MEDIA_URL + 'tmp/' + img_file.name,
                }

            else:
                # Fallback if model missing
                result = {
                    'label': 'Model not loaded',
                    'confidence': 0,
                    'vaccine': 'Model not available',
                    'advice': 'Train and place SavedModel in saved_models/poultry_detector',
                    'image_url': settings.MEDIA_URL + 'tmp/' + img_file.name
                }

    return render(request, 'detect_disease.html', {'form': form, 'result': result})

def feed(request):
    return render(request, 'products/feed.html')

def utensils(request):
    return render(request, 'products/utensils.html')

def medicines(request):
    return render(request, 'products/medicines.html')

from django.shortcuts import render, redirect
from django.http import JsonResponse

MEDICINES = {
    "Amoxicillin": {"price": 250, "category": "Antibiotic"},
    "Amprolium": {"price": 180, "category": "Anticoccidial"},
    "Albendazole": {"price": 220, "category": "Dewormer"},
    "Vitamin ADE Supplement": {"price": 300, "category": "Supplements"},
    "Poultry Probiotics": {"price": 350, "category": "Probiotics"},
    "Electrolytes + Glucose": {"price": 200, "category": "Electrolytes"},
}

from .models import Product, Sale

def add_to_cart(request, name, price, category):
    price = int(price)
    cart = request.session.get('cart', {})

    # Update cart session
    if name in cart:
        cart[name]['quantity'] += 1
    else:
        cart[name] = {
            'price': price,
            'category': category,
            'quantity': 1
        }

    request.session['cart'] = cart
    messages.success(request, f"{name} added to cart successfully.")

    # --- IMPORTANT: RECORD SALE IMMEDIATELY ---
    try:
        product = Product.objects.get(name=name)
        Sale.objects.create(product=product, quantity=1)
    except Product.DoesNotExist:
        print("⚠ Product not found in database. Please seed products table.")

    return redirect(request.META.get('HTTP_REFERER', '/'))


def remove_from_cart(request, name):
    cart = request.session.get('cart', {})
    if name in cart:
        del cart[name]
        request.session['cart'] = cart
    return redirect('cart')

def update_cart_quantity(request):
    if request.method == 'POST' and request.is_ajax():
        name = request.POST.get('name')
        quantity = int(request.POST.get('quantity', 1))
        cart = request.session.get('cart', {})

        if name in cart:
            if quantity > 0:
                cart[name]['quantity'] = quantity
            else:
                del cart[name]

        request.session['cart'] = cart
        total = sum(item['price'] * item['quantity'] for item in cart.values())
        return JsonResponse({'success': True, 'total': total})
    return JsonResponse({'success': False})
    
def cart(request):
    cart = request.session.get('cart', {})


    if isinstance(cart, list):
        new_cart = {}
        for item in cart:
            name = item.get('name')
            if name:
                new_cart[name] = {
                    'price': item.get('price', 0),
                    'category': item.get('category', ''),
                    'quantity': item.get('quantity', 1),
                }
        cart = new_cart
        request.session['cart'] = cart
        request.session.modified = True

    # FIX: correct total calculation
    total = sum(item['price'] * item['quantity'] for item in cart.values())

    return render(request, 'cart.html', {
        'cart': cart,
        'total': total
    })


from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required, user_passes_test


# Allow only admin users
def is_admin(user):
    return user.is_superuser


def admin_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_superuser:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, "Invalid admin credentials!")

    return render(request, "admin_login.html")


def admin_logout(request):
    logout(request)
    return redirect('admin_login')


import base64
from io import BytesIO

# --- FIX: USE AGG BACKEND (PREVENTS Tkinter/Tcl ERROR) ---
import matplotlib
matplotlib.use('Agg')          # <<< THIS FIXES THE ERROR
import matplotlib.pyplot as plt
# ---------------------------------------------------------

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Product, Sale


# ----------- CHART FUNCTION -------------
from django.db.models import Sum

def generate_sales_chart():
    sales = (
        Sale.objects
        .values('product__name')
        .annotate(total=Sum('quantity'))
        .order_by('-total')
    )

    product_names = [item['product__name'] for item in sales]
    totals = [item['total'] for item in sales]

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(product_names, totals)
    ax.set_xlabel("Products")
    ax.set_ylabel("Total Sales")
    ax.set_title("Best-Selling Products")
    plt.xticks(rotation=45)

    buffer = BytesIO()
    plt.tight_layout()
    plt.savefig(buffer, format='png')
    buffer.seek(0)

    chart_png = buffer.getvalue()
    graphic = base64.b64encode(chart_png).decode()
    buffer.close()

    return "data:image/png;base64," + graphic


# ---------- ADMIN DASHBOARD ----------
def admin_dashboard(request):
    context = {
        'page': 'dashboard',
        'total_products': Product.objects.count(),
        'total_customers': User.objects.count(),
        'total_sales': Sale.objects.count(),
        'chart_url': generate_sales_chart(),
    }
    return render(request, "admin_dashboard.html", context)



# ---------- PRODUCTS ----------
def admin_products(request):
    products = Product.objects.all()
    context = {
        'page': 'products',
        'products': products
    }
    return render(request, "admin_products.html", context)



def add_product(request):
    if request.method == "POST":
        name = request.POST['name']
        category = request.POST['category']
        price = request.POST['price']

        Product.objects.create(
            name=name,
            category=category,
            price=price
        )

        return redirect('admin_products')

    context = {'page': 'products'}
    return render(request, "add_product.html", context)



def remove_product(request, id):
    Product.objects.filter(id=id).delete()
    return redirect('admin_products')



# ---------- CUSTOMERS ----------
def admin_customers(request):
    customers = User.objects.all()
    context = {
        'page': 'customers',
        'customers': customers
    }
    return render(request, "admin_customers.html", context)



# ---------- SALES ----------
def admin_sales(request):
    context = {
        'page': 'sales',
        'chart_url': generate_sales_chart()
    }
    return render(request, "admin_sales.html", context)
