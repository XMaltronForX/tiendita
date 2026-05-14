from django.urls import path
from .views import (
    inicio,
    redirect_por_rol,
    dashboard_admin,
    dashboard_ejecutivo,
    dashboard_logistico,
    dashboard_finanzas,
    dashboard_institucion,
    dashboard_paciente,
    dashboard_admin,
)

urlpatterns = [
    path('', inicio, name='inicio'),
    path('redirigir/', redirect_por_rol, name='redirect_por_rol'),

    path('admin-dashboard/', dashboard_admin, name='dashboard_admin'),
    path('ejecutivo-dashboard/', dashboard_ejecutivo, name='dashboard_ejecutivo'),
    path('logistico-dashboard/', dashboard_logistico, name='dashboard_logistico'),
    path('finanzas-dashboard/', dashboard_finanzas, name='dashboard_finanzas'),
    path('institucion-dashboard/', dashboard_institucion, name='dashboard_institucion'),
    path('paciente-dashboard/', dashboard_paciente, name='dashboard_paciente'),
    path('admin-dashboard/', dashboard_admin, name='dashboard_admin'),
]