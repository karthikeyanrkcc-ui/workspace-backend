from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Cake, CustomCake, Cart, CartItem, Order, OrderItem

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password')
        extra_kwargs = {'password': {'write_only': True}}
        
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        # Create a cart for the user upon registration
        Cart.objects.create(user=user)
        return user

class CakeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cake
        fields = '__all__'

class CustomCakeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomCake
        fields = '__all__'
        read_only_fields = ('user',)

class CartItemSerializer(serializers.ModelSerializer):
    cake_detail = CakeSerializer(source='cake', read_only=True)
    custom_cake_detail = CustomCakeSerializer(source='custom_cake', read_only=True)
    cake_id = serializers.PrimaryKeyRelatedField(
        queryset=Cake.objects.all(), source='cake', write_only=True, required=False, allow_null=True
    )
    custom_cake_id = serializers.PrimaryKeyRelatedField(
        queryset=CustomCake.objects.all(), source='custom_cake', write_only=True, required=False, allow_null=True
    )
    item_price = serializers.ReadOnlyField()

    class Meta:
        model = CartItem
        fields = ('id', 'cake_detail', 'custom_cake_detail', 'cake_id', 'custom_cake_id', 'quantity', 'item_price')

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Cart
        fields = ('id', 'user', 'created_at', 'items')

class OrderItemSerializer(serializers.ModelSerializer):
    cake_detail = CakeSerializer(source='cake', read_only=True)
    custom_cake_detail = CustomCakeSerializer(source='custom_cake', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ('id', 'cake_detail', 'custom_cake_detail', 'quantity', 'price')

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ('id', 'user', 'status', 'total_price', 'delivery_address', 'contact_details', 'created_at', 'items')
        read_only_fields = ('user', 'status', 'total_price', 'created_at')
