from django.db import models
from orders.models import Orden

class Pago(models.Model):
    METODOS = [
        ('transferencia', 'Transferencia'),
        ('webpay', 'Webpay'),
    ]

    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('autorizado', 'Autorizado'),
        ('rechazado', 'Rechazado'),
        ('anulado', 'Anulado'),
    ]

    orden = models.OneToOneField(Orden, on_delete=models.CASCADE)
    metodo = models.CharField(max_length=20, choices=METODOS, default='webpay')
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    token = models.CharField(max_length=255, blank=True, null=True)
    buy_order = models.CharField(max_length=100, blank=True, null=True)
    session_id = models.CharField(max_length=100, blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pago Orden #{self.orden.id} - {self.estado}"