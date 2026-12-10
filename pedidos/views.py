from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from pedidos.models import ItemPedido
from .serializers import ItemPedidoSerializer, PedidoCreateSerializer


class ItemPedidoView(generics.ListCreateAPIView):
    serializer_class = ItemPedidoSerializer

    def get_queryset(self):
        return ItemPedido.objects.all()

class PedidoCreateView(generics.CreateAPIView):
    serializer_class = PedidoCreateSerializer
    permission_classes = [IsAuthenticated]
