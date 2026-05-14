from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages

from orders.models import Orden
from .models import Pago
from inventory.models import Inventario
from django.http import HttpResponse
from .webpay import tx

@login_required
def pagar_orden(request, orden_id):
    orden = get_object_or_404(Orden, id=orden_id, cliente=request.user)
    pago = get_object_or_404(Pago, orden=orden)

    if request.method == 'POST':

        if pago.estado == 'autorizado':
            messages.warning(request, 'Esta orden ya fue pagada.')
            return redirect('detalle_orden', orden_id=orden.id)

        for detalle in orden.detalles.all():
            inventarios = Inventario.objects.filter(
                producto=detalle.producto,
                stock__gt=0
            ).order_by('id')

            cantidad_restante = detalle.cantidad

            for inventario in inventarios:
                if cantidad_restante <= 0:
                    break

                if inventario.stock >= cantidad_restante:
                    inventario.stock -= cantidad_restante
                    inventario.save()
                    cantidad_restante = 0
                else:
                    cantidad_restante -= inventario.stock
                    inventario.stock = 0
                    inventario.save()

            if cantidad_restante > 0:
                messages.error(
                    request,
                    f'No hay stock suficiente para {detalle.producto.nombre}.'
                )
                return redirect('detalle_orden', orden_id=orden.id)

        pago.estado = 'autorizado'
        pago.save()

        orden.estado = 'aprobada'
        orden.save()

        messages.success(request, 'Pago aprobado correctamente. Stock descontado.')

        return redirect('detalle_orden', orden_id=orden.id)

    return render(request, 'payments/pagar_orden.html', {
        'orden': orden,
        'pago': pago
    })

@login_required
def panel_finanzas(request):
    if request.user.role != 'finanzas':
        return redirect('inicio')

    pagos = Pago.objects.select_related('orden', 'orden__cliente').order_by('-fecha_creacion')

    return render(request, 'payments/panel_finanzas.html', {
        'pagos': pagos
    })

@login_required
def iniciar_webpay(request, orden_id):

    orden = get_object_or_404(
        Orden,
        id=orden_id,
        cliente=request.user
    )

    pago = get_object_or_404(Pago, orden=orden)

    buy_order = f"orden_{orden.id}"
    session_id = str(request.user.id)
    amount = float(pago.monto)

    return_url = "http://127.0.0.1:8000/pagos/webpay/retorno/"

    response = tx.create(
        buy_order,
        session_id,
        amount,
        return_url
    )

    pago.token = response['token']
    pago.buy_order = buy_order
    pago.session_id = session_id
    pago.save()

    return redirect(
        response['url'] + '?token_ws=' + response['token']
    )

@login_required
def retorno_webpay(request):

    token = request.GET.get('token_ws')

    if not token:
        return HttpResponse("Token no recibido")

    response = tx.commit(token)

    buy_order = response['buy_order']

    orden_id = buy_order.replace('orden_', '')

    orden = get_object_or_404(Orden, id=orden_id)

    pago = get_object_or_404(Pago, orden=orden)

    if response['status'] == 'AUTHORIZED':

        # Evitar descontar stock dos veces
        if pago.estado != 'autorizado':

            from inventory.models import Inventario

            for detalle in orden.detalles.all():

                inventarios = Inventario.objects.filter(
                    producto=detalle.producto,
                    stock__gt=0
                ).order_by('id')

                cantidad_restante = detalle.cantidad

                for inventario in inventarios:

                    if cantidad_restante <= 0:
                        break

                    if inventario.stock >= cantidad_restante:

                        inventario.stock -= cantidad_restante
                        inventario.save()

                        cantidad_restante = 0

                    else:

                        cantidad_restante -= inventario.stock

                        inventario.stock = 0
                        inventario.save()

            pago.estado = 'autorizado'
            pago.save()

            orden.estado = 'aprobada'
            orden.save()

    else:

        pago.estado = 'rechazado'
        pago.save()

    return render(request, 'payments/webpay_resultado.html', {
        'response': response,
        'orden': orden,
        'pago': pago
    })