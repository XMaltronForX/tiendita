from rest_framework.generics import ListAPIView, RetrieveAPIView

from products.models import Producto
from inventory.models import Inventario
from .serializers import ProductoSerializer, InventarioSerializer


class InventarioListAPIView(ListAPIView):
    queryset = Inventario.objects.select_related('producto', 'bodega').all()
    serializer_class = InventarioSerializer

class ProductoListAPIView(ListAPIView):
    queryset = Producto.objects.filter(activo=True)
    serializer_class = ProductoSerializer


class ProductoDetailAPIView(RetrieveAPIView):
    queryset = Producto.objects.filter(activo=True)
    serializer_class = ProductoSerializer
    lookup_field = 'codigo'