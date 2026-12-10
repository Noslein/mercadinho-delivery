from django.urls import path
from pedidos.views import AdminPedidoListView, PedidoListCreateView


urlpatterns = [
    path('pedidos/', PedidoListCreateView.as_view(), name='pedido-criar'),
    path('admin/pedidos/', AdminPedidoListView.as_view(), name='admin-pedidos'),
]