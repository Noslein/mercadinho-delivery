from rest_framework import viewsets
from django.shortcuts import render
from .models import Categoria, Produto
from .serializers import CategoriaSerializer, ProdutoSerializer

# Create your views here.
class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.filter(disponivel=True).select_related('categoria')
    serializer_class = ProdutoSerializer