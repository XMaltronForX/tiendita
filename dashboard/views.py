from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from orders.models import Orden
from payments.models import Pago
from inventory.models import Inventario

from django.db.models import Sum

def inicio(request):
    return render(request, 'dashboard/inicio.html')


@login_required
def redirect_por_rol(request):
    user = request.user

    if user.role == 'admin':
        return redirect('dashboard_admin')
    elif user.role == 'ejecutivo':
        return redirect('dashboard_ejecutivo')
    elif user.role == 'logistico':
        return redirect('dashboard_logistico')
    elif user.role == 'finanzas':
        return redirect('dashboard_finanzas')
    elif user.role == 'institucion':
        return redirect('dashboard_institucion')
    elif user.role == 'paciente':
        return redirect('dashboard_paciente')
    else:
        return redirect('inicio')
    
@login_required
def dashboard_admin(request):
    return render(request, 'dashboard/admin.html')

@login_required
def dashboard_ejecutivo(request):
    return render(request, 'dashboard/ejecutivo.html')

@login_required
def dashboard_logistico(request):
    return render(request, 'dashboard/logistico.html')

@login_required
def dashboard_finanzas(request):
    return render(request, 'dashboard/finanzas.html')

@login_required
def dashboard_institucion(request):
    return render(request, 'dashboard/institucion.html')

@login_required
def dashboard_paciente(request):
    return render(request, 'dashboard/paciente.html')


@login_required
def dashboard_admin(request):

    if request.user.role != 'admin':
        return redirect('inicio')

    total_ventas = Pago.objects.filter(
        estado='autorizado'
    ).aggregate(
        total=Sum('monto')
    )['total'] or 0

    total_ordenes = Orden.objects.count()

    ordenes_pendientes = Orden.objects.filter(
        estado='pendiente'
    ).count()

    pagos_aprobados = Pago.objects.filter(
        estado='autorizado'
    ).count()

    bajo_stock = Inventario.objects.filter(
        stock__lte=5
    )

    return render(request, 'dashboard/admin_dashboard.html', {
        'total_ventas': total_ventas,
        'total_ordenes': total_ordenes,
        'ordenes_pendientes': ordenes_pendientes,
        'pagos_aprobados': pagos_aprobados,
        'bajo_stock': bajo_stock,
    })