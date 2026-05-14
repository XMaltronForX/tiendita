from django.urls import path
from .views import ProductoListAPIView, ProductoDetailAPIView, InventarioListAPIView

urlpatterns = [
    path('v1/productos/', ProductoListAPIView.as_view(), name='api_productos'),
    path('v1/productos/<str:codigo>/', ProductoDetailAPIView.as_view(), name='api_producto_detalle'),
    path('v1/inventario/', InventarioListAPIView.as_view(), name='api_inventario'),
]