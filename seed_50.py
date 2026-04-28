import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from shop.models import Cake

flavors = ["Chocolate", "Vanilla", "Red Velvet", "Strawberry", "Lemon", "Caramel", "Coffee", "Matcha", "Mango", "Blueberry", "Pistachio", "Coconut"]
types = ["Truffle", "Sponge Cake", "Cheesecake", "Pound Cake", "Chiffon Cake", "Lava Cake", "Mousse", "Cupcake", "Layer Cake", "Genoise", "Cake"]
adjectives = ["Rich", "Delightful", "Classic", "Lush", "Fresh", "Decadent", "Heavenly", "Sweet", "Dreamy", "Signature", "Ultimate", "Premium"]

cakes_to_seed = []
for i in range(1, 51):
    flavor = random.choice(flavors)
    t = random.choice(types)
    adj = random.choice(adjectives)
    
    name = f"{adj} {flavor} {t} {i}"
    desc = f"A {adj.lower()} {flavor.lower()} {t.lower()} crafted to perfection."
    price = round(random.uniform(15.0, 50.0), 2)
    rating = round(random.uniform(4.0, 5.0), 1)
    
    # Use random integer for diverse images
    image_url = f"https://loremflickr.com/400/300/cake?lock={i}"
    
    cakes_to_seed.append({
        "name": name,
        "description": desc,
        "price": price,
        "flavor": flavor,
        "rating": rating,
        "image_url": image_url
    })

for c in cakes_to_seed:
    Cake.objects.get_or_create(name=c['name'], defaults=c)

print(f"Seeded database with {len(cakes_to_seed)} cakes!")
