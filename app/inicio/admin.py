from django.contrib import admin
from .models import Empresa   # <- Importa desde models.py en la misma carpeta

@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'ubicacion', 'frase')