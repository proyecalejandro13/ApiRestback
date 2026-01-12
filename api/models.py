from django.db import models
from django.contrib.auth.models import User

class Sala(models.Model):
    nombre = models.CharField(max_length=50)
    capacidad = models.PositiveIntegerField()

class Reserva(models.Model):
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    cliente = models.CharField(max_length=100)
    fecha = models.DateField()
    hora = models.TimeField()

    