from django.shortcuts import render
from .models import *

# Copyright Norman Beltran

def home(request):
    return render(request, "entidades/index.html")

def cursos_y_entrenamientos(request):
    contexto = {"cursos_y_entrenamientos": CursosyEntrenamientos.objects.all()}
    return render(request, "entidades/cursos_y_entrenamientos.html", contexto)

def jugadores_y_entrenadores(request):
    return render(request, "entidades/jugadores_y_entrenadores.html")

def redes(request):
    return render(request, "entidades/redes.html")

def tienda(request):
    return render(request, "entidades/tienda.html")
