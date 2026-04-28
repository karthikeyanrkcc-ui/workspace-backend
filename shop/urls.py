from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView, CakeViewSet, CustomCakeViewSet, CartView, CartItemViewSet, OrderViewSet

router = DefaultRouter()
router.register(r'cakes', CakeViewSet, basename='cake')
router.register(r'custom-cakes', CustomCakeViewSet, basename='custom-cake')
router.register(r'cart/items', CartItemViewSet, basename='cart-item')
router.register(r'orders', OrderViewSet, basename='order')

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='refresh'),
    path('cart/', CartView.as_view(), name='cart'),
    path('', include(router.urls)),
]
