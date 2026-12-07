from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.urls import path
from usuarios.views import MeView, RegisterView


urlpatterns = [
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('refresh/', TokenRefreshView.as_view(), name='refresh'),
    path('registro/', RegisterView.as_view(), name='registro'),
    path('me/', MeView.as_view(), name='me'),
]