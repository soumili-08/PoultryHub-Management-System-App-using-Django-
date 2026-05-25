# scripts/seed_products.py
from accounts.models import Product   # use the correct app label (you used 'accounts')
from decimal import Decimal

PRODUCTS = [
    # Feed (category must match your model choices: 'Feed', 'Medicines', 'Utensils', 'Chickens')
    {"name": "Broiler Feed", "category": "Feed", "description": "High-protein feed for rapid growth.", "price": "1250.00"},
    {"name": "Layer Feed", "category": "Feed", "description": "High calcium for better eggshells.", "price": "1150.00"},
    {"name": "Broiler Breeder Feed", "category": "Feed", "description": "Nutrition for parent stock.", "price": "1380.00"},
    {"name": "Layer Breeder Feed", "category": "Feed", "description": "Supports fertility in breeding hens.", "price": "1320.00"},
    {"name": "Flock Raiser Feed", "category": "Feed", "description": "For mixed flock of young birds.", "price": "1190.00"},
    {"name": "Game Bird Feed", "category": "Feed", "description": "High-energy feed for turkeys, quails.", "price": "1480.00"},
    {"name": "Fermented Feed", "category": "Feed", "description": "Probiotic-rich soaked grains.", "price": "980.00"},
    {"name": "Cracked Corn", "category": "Feed", "description": "Energy booster — not a complete feed.", "price": "820.00"},

    # Medicines
    {"name": "Amoxicillin", "category": "Medicines", "description": "Antibiotic for bacterial infections.", "price": "250.00"},
    {"name": "Amprolium", "category": "Medicines", "description": "Anticoccidial for coccidiosis.", "price": "180.00"},
    {"name": "Albendazole", "category": "Medicines", "description": "Dewormer for internal parasites.", "price": "220.00"},
    {"name": "Vitamin ADE Supplement", "category": "Medicines", "description": "Vitamins for growth & immunity.", "price": "300.00"},
    {"name": "Poultry Probiotics", "category": "Medicines", "description": "Improves gut health naturally.", "price": "350.00"},
    {"name": "Electrolytes + Glucose", "category": "Medicines", "description": "Hydration support & energy.", "price": "200.00"},

    # Utensils
    {"name": "Poultry Feeder", "category": "Utensils", "description": "Durable feeder to reduce waste.", "price": "450.00"},
    {"name": "Poultry Drinker", "category": "Utensils", "description": "Clean, continuous water supply.", "price": "380.00"},
    {"name": "Brooder Heating Lamp", "category": "Utensils", "description": "Heat for chicks.", "price": "1200.00"},
    {"name": "Nest Box", "category": "Utensils", "description": "Comfortable space for laying.", "price": "950.00"},
    {"name": "Roosting Bars", "category": "Utensils", "description": "Perches for resting.", "price": "600.00"},
    {"name": "Poultry Transport Cage", "category": "Utensils", "description": "Transport crates.", "price": "1550.00"},
    {"name": "Automatic Egg Incubator", "category": "Utensils", "description": "Hatches eggs artificially.", "price": "8500.00"},
    {"name": "Vaccination Syringe Kit", "category": "Utensils", "description": "Accurate vaccine application.", "price": "450.00"},
    {"name": "Cleaning Tools Set", "category": "Utensils", "description": "Shovel & tools for cleaning.", "price": "900.00"},
    {"name": "Poultry Fogger", "category": "Utensils", "description": "Cooling and disinfection misting.", "price": "3200.00"},
    {"name": "Thermo-Hygrometer", "category": "Utensils", "description": "Measures temp & humidity.", "price": "650.00"},
]

created = 0
for p in PRODUCTS:
    obj, created_flag = Product.objects.get_or_create(
        name=p["name"],
        defaults={
            "category": p["category"],
            "description": p["description"],
            "price": Decimal(p["price"]),
        }
    )
    if created_flag:
        created += 1

print(f"Seed complete. {created} products added.")
