from django.db import models

# Modelo de negocio de la Aplicación
class CursosyEntrenamientos(models.Model):
    nombre = models.CharField(max_length=50)
    horario = models.IntegerField()
    
class JugadoresyEntrenadores(models.Model):
    nombre = models.CharField(max_length=60)
    apellido = models.CharField(max_length=60)
    email = models.EmailField()
    
class Tienda(models.Model):
    nombre = models.CharField(max_length=60)
    apellido = models.CharField(max_length=60)
    email = models.EmailField()
    profesion = models.CharField(max_length=50)
    
class Redes(models.Model):
    nombre = models.CharField(max_length=50)
    fechaEntrega = models.DateField()
    entregado = models.BooleanField()
    