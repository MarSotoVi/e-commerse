from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import *

@receiver(pre_save, sender=Orden)
def actualizar_stock_al_cambiar_estado(sender, instance, **kwargs):
    if not instance.pk:
        # Orden nueva, no hacemos nada
        return

    # Obtener la orden anterior desde DB
    orden_vieja = Orden.objects.get(pk=instance.pk)

    # Caso 1: pendiente → aceptado
    if orden_vieja.estado == 'pendiente' and instance.estado == 'aceptado':
        for item in instance.productos.all():
            producto = item.producto
            producto.stock -= item.cantidad
            producto.save()

    # Caso 2: aceptado → pendiente (revertir stock)
    elif orden_vieja.estado == 'aceptado' and instance.estado == 'pendiente':
        for item in instance.productos.all():
            producto = item.producto
            producto.stock += item.cantidad
            producto.save()
