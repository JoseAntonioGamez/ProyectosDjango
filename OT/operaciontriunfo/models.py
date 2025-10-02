from django.conf import settings
from django.db import models
from django.utils import timezone

class Concursante(models.Model):
    perfil = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=200)
    genero = models.CharField(max_length=200)

    def str(self):
        return "Nombre:"+self.nombre

class Profesor(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion_profesor = models.TextField()
    fecha_inicio = models.DateTimeField(default=timezone.now)

    def str(self):
        return "Nombre:"+self.nombre

class Jurado(models.Model):
    nombre = models.CharField(max_length=200)
    oficio = models.CharField(max_length=200)
    fecha_entrada_concurso = models.DateTimeField(default=timezone.now)

    def str(self):
        return "Nombre:"+self.nombre