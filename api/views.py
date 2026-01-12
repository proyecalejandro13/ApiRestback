from django.shortcuts import render
from rest_framework import viewsets
from .models import Reserva, Sala
from .serializers import ReservaSerializer, SalaSerializer
from rest_framework.permissions import IsAuthenticated

class SalaViewSet(viewsets.ModelViewSet):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer
    permission_classes = [IsAuthenticated] # Solo usuarios logueados pueden ver/crear salas

class ReservaViewSet(viewsets.ModelViewSet):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer
    permission_classes = [IsAuthenticated]
# Create your views here.
