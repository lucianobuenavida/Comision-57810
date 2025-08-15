
from django.urls import path, include 
from entidades.views import *

urlpatterns = [
    path('', home, name="home"),
    path('cursos_y_entrenamientos', cursos_y_entrenamientos, name="cursos_y_entrenamientos"),
    path('jugadores_y_entrenadores', jugadores_y_entrenadores, name="jugadores_y_entrenadores"),
    path('redes', redes, name="redes"),
    path('tienda', tienda, name="tienda"),
]