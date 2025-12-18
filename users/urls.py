from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    CustomTokenObtainPairView,
    UserCreateView,
    UserDetailView,
    reset_password,
    reset_password_confirm,
)

urlpatterns = [
    path('register/', UserCreateView.as_view(), name='user-register'),
    path('login/', CustomTokenObtainPairView.as_view(), name='token-obtain-pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('me/', UserDetailView.as_view(), name='user-detail'),
    path('reset_password/', reset_password, name='reset-password'),
    path('reset_password_confirm/', reset_password_confirm, name='reset-password-confirm'),
]
