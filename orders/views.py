from decimal import Decimal
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from products.models import Producto
from .models import Orden, DetalleOrden
from payments.models import Pago
from django.utils import timezone

@login_required
def checkout(request):
    carrito = request.session.get('carrito', {})

    if not carrito:
        return redirect('ver_carrito')

    total = Decimal('0')

    for item in carrito.values():
        subtotal = Decimal(str(item['precio'])) * item['cantidad']
        item['subtotal'] = subtotal
        total += subtotal

    if request.method == 'POST':
        tipo_despacho = request.POST.get('tipo_despacho')

        if tipo_despacho not in ['normal', 'express']:
            tipo_despacho = 'normal'

        orden = Orden.objects.create(
            cliente=request.user,
            tipo_despacho=tipo_despacho,
            total=total,
            estado='pendiente'
        )
        Pago.objects.create(
        orden=orden,
        metodo='webpay',
        estado='pendiente',
        monto=total
        )
        

        for producto_id, item in carrito.items():
            producto = get_object_or_404(Producto, id=producto_id)

            DetalleOrden.objects.create(
                orden=orden,
                producto=producto,
                cantidad=item['cantidad'],
                precio_unitario=Decimal(str(item['precio'])),
                subtotal=Decimal(str(item['precio'])) * item['cantidad']
            )

        request.session['carrito'] = {}

        return redirect('detalle_orden', orden_id=orden.id)

    return render(request, 'orders/checkout.html', {
        'carrito': carrito,
        'total': total
    })


@login_required
def mis_ordenes(request):
    ordenes = Orden.objects.filter(cliente=request.user).order_by('-fecha_creacion')
    return render(request, 'orders/mis_ordenes.html', {'ordenes': ordenes})


@login_required
def detalle_orden(request, orden_id):
    orden = get_object_or_404(Orden, id=orden_id, cliente=request.user)
    return render(request, 'orders/detalle_orden.html', {'orden': orden})


@login_required
def ordenes_logistica(request):

    if request.user.role != 'logistico':
        return redirect('inicio')

    ordenes = Orden.objects.filter(
        estado__in=['aprobada', 'preparacion']
    ).order_by('-fecha_creacion')

    return render(request, 'orders/ordenes_logistica.html', {
        'ordenes': ordenes
    })


@login_required
def preparar_orden(request, orden_id):

    if request.user.role != 'logistico':
        return redirect('inicio')

    orden = get_object_or_404(Orden, id=orden_id)

    orden.estado = 'preparacion'
    orden.save()

    return redirect('ordenes_logistica')


@login_required
def despachar_orden(request, orden_id):

    if request.user.role != 'logistico':
        return redirect('inicio')

    orden = get_object_or_404(Orden, id=orden_id)

    if request.method == 'POST':

        courier = request.POST.get('courier')
        tracking = request.POST.get('tracking')

        orden.estado = 'despachada'
        orden.courier = courier
        orden.numero_seguimiento = tracking
        orden.fecha_despacho = timezone.now()

        orden.save()

        return redirect('ordenes_logistica')

    return render(request, 'orders/despachar_orden.html', {
        'orden': orden
    })

@login_required
def entregar_orden(request, orden_id):

    if request.user.role != 'logistico':
        return redirect('inicio')

    orden = get_object_or_404(Orden, id=orden_id)

    orden.estado = 'entregada'
    orden.fecha_entrega = timezone.now()

    orden.save()

    return redirect('ordenes_logistica')

@login_required
def panel_ejecutivo(request):
    if request.user.role != 'ejecutivo':
        return redirect('inicio')

    ordenes = Orden.objects.filter(
        estado='pendiente'
    ).order_by('-fecha_creacion')

    return render(request, 'orders/panel_ejecutivo.html', {
        'ordenes': ordenes
    })


@login_required
def aprobar_orden_ejecutivo(request, orden_id):
    if request.user.role != 'ejecutivo':
        return redirect('inicio')

    orden = get_object_or_404(Orden, id=orden_id)
    orden.estado = 'aprobada'
    orden.save()

    return redirect('panel_ejecutivo')


@login_required
def rechazar_orden_ejecutivo(request, orden_id):
    if request.user.role != 'ejecutivo':
        return redirect('inicio')

    orden = get_object_or_404(Orden, id=orden_id)
    orden.estado = 'cancelada'
    orden.save()

    return redirect('panel_ejecutivo')