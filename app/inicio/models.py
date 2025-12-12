from django.contrib.auth.models import User
from django.db import models

class Empresa(models.Model):
    nombre = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=200)
    frase = models.TextField(blank=True, null=True)
    imagen = models.ImageField(upload_to='empresa/', blank=True, null=True)
    qr = models.ImageField(upload_to='empresa/qr/', blank=True, null=True)

    def __str__(self):
        return self.nombre


