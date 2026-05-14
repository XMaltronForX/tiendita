from django.shortcuts import redirect, render, get_object_or_404
from products.models import Producto
from inventory.models import Inventario
from django.db.models import Sum
from django.contrib import messages

def agregar_al_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id, activo=True)

    stock_total = Inventario.objects.filter(
        producto=producto
    ).aggregate(
        total=Sum('stock')
    )['total'] or 0

    carrito = request.session.get('carrito', {})
    producto_id_str = str(producto_id)

    cantidad_actual = 0

    if producto_id_str in carrito:
        cantidad_actual = carrito[producto_id_str]['cantidad']

    if cantidad_actual + 1 > stock_total:
        messages.error(request, 'No hay suficiente stock disponible.')
        return redirect('lista_productos')

    if producto_id_str in carrito:
        carrito[producto_id_str]['cantidad'] += 1
    else:
        carrito[producto_id_str] = {
            'nombre': producto.nombre,
            'precio': float(producto.precio),
            'cantidad': 1,
        }

    request.session['carrito'] = carrito

    return redirect('ver_carrito')


def ver_carrito(request):
    carrito = request.session.get('carrito', {})
    total = 0

    for item in carrito.values():
        item['subtotal'] = item['precio'] * item['cantidad']
        total += item['subtotal']

    return render(request, 'cart/ver_carrito.html', {
        'carrito': carrito,
        'total': total
    })


def eliminar_del_carrito(request, producto_id):
    carrito = request.session.get('carrito', {})
    producto_id_str = str(producto_id)

    if producto_id_str in carrito:
        del carrito[producto_id_str]

    request.session['carrito'] = carrito
    return redirect('ver_carrito')