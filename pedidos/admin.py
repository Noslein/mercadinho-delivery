from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Pedido, ItemPedido

# Register your models here.

admin.site.register(Pedido)
admin.site.register(ItemPedido)

