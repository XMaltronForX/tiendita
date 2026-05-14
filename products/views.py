from django.shortcuts import render, get_object_or_404
from .models import Producto
from inventory.models import Inventario
from django.db.models import Sum

def lista_productos(request):
    productos = Producto.objects.filter(activo=True)

    for producto in productos:
        stock_total = Inventario.objects.filter(
            producto=producto
        ).aggregate(
            total=Sum('stock')
        )['total']

        producto.stock_total = stock_total or 0

    return render(request, 'products/lista_productos.html', {
        'productos': productos
    })


def detalle_producto(request, id):
    producto = get_object_or_404(Producto, id=id, activo=True)
    return render(request, 'products/detalle_producto.html', {'producto': producto})