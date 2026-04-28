from rest_framework import generics, viewsets, status, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend
from django.contrib.auth.models import User
from .models import Cake, CustomCake, Cart, CartItem, Order, OrderItem
from .serializers import (
    UserSerializer, CakeSerializer, CustomCakeSerializer, 
    CartSerializer, CartItemSerializer, OrderSerializer
)

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = UserSerializer

class CakeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Cake.objects.all()
    serializer_class = CakeSerializer
    permission_classes = (permissions.AllowAny,)
    filter_backends = [DjangoFilterBackend]
    filterset_fields = {
        'price': ['gte', 'lte'],
        'flavor': ['exact', 'icontains'],
        'rating': ['gte', 'lte'],
    }

class CustomCakeViewSet(viewsets.ModelViewSet):
    serializer_class = CustomCakeSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return CustomCake.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        shape = serializer.validated_data.get('shape', '')
        flavor = serializer.validated_data.get('flavor', '')
        price = 20.0 # base price
        if shape.lower() == 'heart': price += 5
        elif shape.lower() == 'square': price += 2
        if flavor.lower() == 'chocolate': price += 3
        serializer.save(user=self.request.user, price=price)

class CartView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)

class CartItemViewSet(viewsets.ModelViewSet):
    serializer_class = CartItemSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return CartItem.objects.filter(cart__user=self.request.user)

    def perform_create(self, serializer):
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        cake_obj = serializer.validated_data.get('cake')
        custom_cake_obj = serializer.validated_data.get('custom_cake')
        quantity = serializer.validated_data.get('quantity', 1)
        
        if cake_obj:
            item, created = CartItem.objects.get_or_create(cart=cart, cake=cake_obj, defaults={'quantity': quantity})
            if not created:
                item.quantity += quantity
                item.save()
            serializer.instance = item
            return
        elif custom_cake_obj:
            item, created = CartItem.objects.get_or_create(cart=cart, custom_cake=custom_cake_obj, defaults={'quantity': quantity})
            if not created:
                item.quantity += quantity
                item.save()
            serializer.instance = item
            return
            
        serializer.save(cart=cart)

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by('-created_at')

    def create(self, request, *args, **kwargs):
        try:
            cart = Cart.objects.get(user=request.user)
            items = cart.items.all()
        except Cart.DoesNotExist:
            return Response({'detail': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)

        if not items:
            return Response({'detail': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)

        total_price = sum(item.item_price for item in items)
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order = serializer.save(user=request.user, total_price=total_price)

        for item in items:
            OrderItem.objects.create(
                order=order,
                cake=item.cake,
                custom_cake=item.custom_cake,
                quantity=item.quantity,
                price=item.item_price / item.quantity if item.quantity > 0 else 0
            )

        # Clear cart
        items.delete()
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
