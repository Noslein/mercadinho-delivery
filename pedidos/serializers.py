from django.db import transaction
from rest_framework import serializers
from catalogo.models import Produto
from .models import Pedido, ItemPedido

class ItemPedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemPedido
        fields = ('produto', 'quantidade')


class PedidoCreateSerializer(serializers.ModelSerializer):
    itens = ItemPedidoSerializer(many=True)

    class Meta:
        model = Pedido
        fields = ('endereco', 'pagamento', 'itens')

    def create(self, validated_data):
        itens_data = validated_data.pop('itens')
        cliente = self.context['request'].user

        with transaction.atomic():
            pedido = Pedido.objects.create(cliente=cliente, total=0, **validated_data)
            total = 0

            for item_data in itens_data:
                produto = Produto.objects.select_for_update().get(pk=item_data['produto'].pk)
                quantidade = item_data['quantidade']

                if not produto.disponivel:
                    raise serializers.ValidationError(f"O produto: {produto.nome} não está disponível no momento.")
                if produto.estoque < quantidade:
                    raise serializers.ValidationError(f"Estoque insuficiente para o produto: {produto.nome}.")

                ItemPedido.objects.create(
                    pedido=pedido, 
                    produto=produto, 
                    quantidade=quantidade, 
                    preco_unitario=produto.preco
                )
                produto.estoque -= quantidade
                produto.save()
                total += produto.preco * quantidade

            pedido.total = total
            pedido.save()

        return pedido

class ItemPedidoLeituraSerializer(serializers.ModelSerializer):
    produto = serializers.StringRelatedField()

    class Meta:
        model = ItemPedido
        fields = ('produto', 'quantidade', 'preco_unitario')
        read_only_fields = ('quantidade', 'preco_unitario')

class PedidoSerializer(serializers.ModelSerializer):
    itens = ItemPedidoLeituraSerializer(many=True, read_only=True)

    class Meta:
        model = Pedido
        fields = ('id', 'endereco', 'pagamento', 'total', 'itens', 'criado_em', 'status')
        read_only_fields = fields