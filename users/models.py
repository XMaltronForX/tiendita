from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Administrador'),
        ('ejecutivo', 'Ejecutivo'),
        ('logistico', 'Operador Logístico'),
        ('finanzas', 'Analista de Finanzas'),
        ('institucion', 'Institución'),
        ('paciente', 'Paciente'),
    ]

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return f"{self.email} - {self.role}"