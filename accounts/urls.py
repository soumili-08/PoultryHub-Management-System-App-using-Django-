from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.products, name='products'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('detect-disease/', views.detect_disease, name='detect_disease'),
    path('products/feed/', views.feed, name='feed'),
    path('products/utensils/', views.utensils, name='utensils'),
    path('products/medicines/', views.medicines, name='medicines'),
    path('add-to-cart/<str:name>/<int:price>/<str:category>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<str:name>/', views.remove_from_cart, name='remove_from_cart'),
    path('update-cart-quantity/', views.update_cart_quantity, name='update_cart_quantity'),
    path('cart/', views.cart, name='cart'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-products/', views.admin_products, name='admin_products'),
    path('admin-customers/', views.admin_customers, name='admin_customers'),
    path('admin-sales/', views.admin_sales, name='admin_sales'),
    path('add-product/', views.add_product, name='add_product'),
    path('remove-product/<int:id>/', views.remove_product, name='remove_product'),
    
]

