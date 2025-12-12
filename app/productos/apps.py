# apps.py
from django.apps import AppConfig

class ProductosConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app.productos'

    def ready(self):
        import app.productos.signals
