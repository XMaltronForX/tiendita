from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegistroPacienteForm
from .models import User
from django.contrib.auth import login

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('redirect_por_rol')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')

    return render(request, 'users/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')

def registro_paciente(request):
    if request.method == 'POST':
        form = RegistroPacienteForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = 'paciente'
            user.save()
            login(request, user)
            return redirect('dashboard_paciente')
    else:
        form = RegistroPacienteForm()

    return render(request, 'users/registro.html', {'form': form})