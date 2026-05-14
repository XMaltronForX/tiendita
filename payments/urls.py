
from django.urls import path
from .views import pagar_orden, panel_finanzas,iniciar_webpay,retorno_webpay

urlpatterns = [
    path('pagar/<int:orden_id>/', pagar_orden, name='pagar_orden'),
    path('finanzas/', panel_finanzas, name='panel_finanzas'),
    path(
    'webpay/<int:orden_id>/',
    iniciar_webpay,
    name='iniciar_webpay'
),

path(
    'webpay/retorno/',
    retorno_webpay,
    name='retorno_webpay'
),
]