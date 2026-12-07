from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.urls import path
from usuarios.views import RegisterView


urlpatterns = [
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('refresh/', TokenRefreshView.as_view(), name='refresh'),
    path('registro/', RegisterView.as_view(), name='registro'),
]