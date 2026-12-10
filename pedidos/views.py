from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from usuarios.permissions import EhAdmin
from .models import Pedido
from .serializers import PedidoCreateSerializer, PedidoSerializer

class PedidoListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Pedido.objects.filter(cliente=self.request.user).prefetch_related('itens__produto')

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return PedidoCreateSerializer
        return PedidoSerializer

class AdminPedidoListView(generics.ListAPIView):
    permission_classes = [EhAdmin]
    queryset = Pedido.objects.all().prefetch_related('itens__produto')
    serializer_class = PedidoSerializer