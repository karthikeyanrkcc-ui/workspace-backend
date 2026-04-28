import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from shop.models import Cake

cakes = [
    {"name": "Chocolate Truffle", "description": "Rich dark chocolate cake with ganache.", "price": 25.00, "flavor": "Chocolate", "rating": 4.8, "image_url": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=500&q=80"},
    {"name": "Vanilla Bean", "description": "Classic vanilla cake with buttercream.", "price": 20.00, "flavor": "Vanilla", "rating": 4.5, "image_url": "https://images.unsplash.com/photo-1588195538326-c5b1e9f80a1b?w=500&q=80"},
    {"name": "Red Velvet Dream", "description": "Lush red velvet with cream cheese frosting.", "price": 30.00, "flavor": "Red Velvet", "rating": 4.9, "image_url": "https://images.unsplash.com/photo-1616541823729-00fe0aacd32c?w=500&q=80"},
    {"name": "Strawberry Shortcake", "description": "Fresh strawberries and whipped cream.", "price": 28.00, "flavor": "Strawberry", "rating": 4.6, "image_url": "https://images.unsplash.com/photo-1565958011703-44f9829ba187?w=500&q=80"},
]

for c in cakes:
    Cake.objects.get_or_create(name=c['name'], defaults=c)

print("Seeded database with cakes!")
