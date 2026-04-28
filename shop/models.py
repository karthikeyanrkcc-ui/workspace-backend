from django.db import models
from django.contrib.auth.models import User

# Standard Cake Model
class Cake(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image_url = models.URLField(max_length=500, blank=True, null=True)
    flavor = models.CharField(max_length=100)
    rating = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

# Custom Cake Built by User
class CustomCake(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='custom_cakes')
    shape = models.CharField(max_length=100)
    flavor = models.CharField(max_length=100)
    cream_type = models.CharField(max_length=100)
    custom_message = models.CharField(max_length=200, blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Custom {self.flavor} Cake for {self.user.username}"

# Shopping Cart
class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    cake = models.ForeignKey(Cake, on_delete=models.SET_NULL, null=True, blank=True)
    custom_cake = models.ForeignKey(CustomCake, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.PositiveIntegerField(default=1)
    
    @property
    def item_price(self):
        if self.cake:
            return self.cake.price * self.quantity
        elif self.custom_cake:
            return self.custom_cake.price * self.quantity
        return 0

# Orders
class Order(models.Model):
    STATUS_CHOICES = (
        ('Ordered', 'Ordered'),
        ('Baking', 'Baking'),
        ('Out for Delivery', 'Out for Delivery'),
        ('Delivered', 'Delivered'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Ordered')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_address = models.TextField()
    contact_details = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    cake = models.ForeignKey(Cake, on_delete=models.SET_NULL, null=True, blank=True)
    custom_cake = models.ForeignKey(CustomCake, on_delete=models.SET_NULL, null=True, blank=True)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2) # Price at checkout time
