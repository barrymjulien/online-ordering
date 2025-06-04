from django.urls import path
from .views import UserRegistrationAPIView, UserLogoutAPIView, UserProfileAPIView # Added UserProfileAPIView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework.routers import DefaultRouter
from .views import AddressViewSet # Added AddressViewSet

router = DefaultRouter()
router.register(r'users/me/addresses', AddressViewSet, basename='user-address')

urlpatterns = [
    path('auth/register/', UserRegistrationAPIView.as_view(), name='user-register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/logout/', UserLogoutAPIView.as_view(), name='user-logout'),
    path('users/me/', UserProfileAPIView.as_view(), name='user-profile'),
]

urlpatterns += router.urls
