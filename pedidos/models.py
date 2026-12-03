from django.db import models
from django.conf import settings

# Create your models here.
class Pedido(models.Model):
    STATUS_CHOICES = [
        ('RECEBIDO', 'Recebido'),
        ('EM_SEPARACAO', 'Em separação'),
        ('SAIU_PARA_ENTREGA', 'Saiu para entrega'),
        ('ENTREGUE', 'Entregue'),
        ('CANCELADO', 'Cancelado')
    ]

    cliente = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='pedidos')
    endereco = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='RECEBIDO')
    pagamento = models.CharField(max_length=20, choices=[('cartao', 'Cartão de Crédito'), ('boleto', 'Boleto Bancário'), ('pix', 'PIX')], default='pix')
    total = models.DecimalField(max_digits=10, decimal_places=2)
    entregador = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='entregas')
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
          return f"Pedido #{self.id} - {self.cliente} - {self.status}"

class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey('catalogo.Produto', on_delete=models.PROTECT)
    quantidade = models.PositiveIntegerField(default=1)
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantidade} x {self.produto.nome} - Pedido #{self.pedido.id}"