from django.urls import path
from pedidos.views import PedidoCreateView


urlpatterns = [
    path('pedidos/', PedidoCreateView.as_view(), name='pedido-criar')
]