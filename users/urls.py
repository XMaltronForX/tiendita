from django.urls import path
from .views import login_view, logout_view, registro_paciente

urlpatterns = [
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('registro/', registro_paciente, name='registro_paciente'),
]