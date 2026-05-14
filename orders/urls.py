from django.urls import path

from .views import (
    checkout,
    mis_ordenes,
    detalle_orden,
    ordenes_logistica,
    preparar_orden,
    despachar_orden,
    entregar_orden,
    panel_ejecutivo,
    aprobar_orden_ejecutivo,
    rechazar_orden_ejecutivo,
)

urlpatterns = [
    path('checkout/', checkout, name='checkout'),
    path('mis-ordenes/', mis_ordenes, name='mis_ordenes'),
    path('<int:orden_id>/', detalle_orden, name='detalle_orden'),

    path('logistica/', ordenes_logistica, name='ordenes_logistica'),

    path(
        'preparar/<int:orden_id>/',
        preparar_orden,
        name='preparar_orden'
    ),

    path(
        'despachar/<int:orden_id>/',
        despachar_orden,
        name='despachar_orden'
    ),
    path(
    'entregar/<int:orden_id>/',
    entregar_orden,
    name='entregar_orden'
),
path('ejecutivo/', panel_ejecutivo, name='panel_ejecutivo'),
path('ejecutivo/aprobar/<int:orden_id>/', aprobar_orden_ejecutivo, name='aprobar_orden_ejecutivo'),
path('ejecutivo/rechazar/<int:orden_id>/', rechazar_orden_ejecutivo, name='rechazar_orden_ejecutivo'),
]