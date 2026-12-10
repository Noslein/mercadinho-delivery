from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include('catalogo.urls')),
    path('api/v1/', include('pedidos.urls')),
    path('api/v1/auth/', include('usuarios.urls')),
]
