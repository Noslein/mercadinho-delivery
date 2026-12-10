from django.urls import path
from pedidos.views import PedidoListCreateView


urlpatterns = [
    path('pedidos/', PedidoListCreateView.as_view(), name='pedido-criar')
]