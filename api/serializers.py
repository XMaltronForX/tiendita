from rest_framework import serializers
from django.db.models import Sum

from products.models import Producto
from inventory.models import Inventario

class InventarioSerializer(serializers.ModelSerializer):
    producto = serializers.CharField(source='producto.nombre')
    codigo_producto = serializers.CharField(source='producto.codigo')
    bodega = serializers.CharField(source='bodega.nombre')

    class Meta:
        model = Inventario
        fields = [
            'codigo_producto',
            'producto',
            'bodega',
            'stock',
            'lote',
            'fecha_vencimiento',
        ]
        
class ProductoSerializer(serializers.ModelSerializer):
    categoria = serializers.CharField(source='categoria.nombre')
    stock_total = serializers.SerializerMethodField()

    class Meta:
        model = Producto
        fields = [
            'codigo',
            'nombre',
            'descripcion',
            'categoria',
            'precio',
            'stock_total',
            'activo',
        ]

    def get_stock_total(self, obj):
        total = Inventario.objects.filter(producto=obj).aggregate(
            total=Sum('stock')
        )['total']

        return total or 0