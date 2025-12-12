from django.db import models
from django.contrib import admin
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from.models import *


# ------------------------
# MODELO DE CATEGORÍAS
# ------------------------
class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    semanal= models.BooleanField(default=False)
    imagen = models.ImageField(
        upload_to='categorias/', blank=True, null=True,
        help_text="Imagen representativa de la categoría"
    )
    padre = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        related_name='subcategorias',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.nombre

    @property
    def es_subcategoria(self):
        return self.padre is not None


# ------------------------
# MODELO DE PRODUCTOS
# ------------------------
class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    esta_oferta = models.BooleanField(default=False)
    favorito = models.BooleanField(default=False)
    precio_oferta = models.DecimalField(
        max_digits=10, decimal_places=2,
        blank=True, null=True,
        help_text="Precio con descuento (requerido si está en oferta)"
    )
    stock = models.PositiveIntegerField()
    fecha_creado = models.DateTimeField(auto_now_add=True)
    estado = models.BooleanField(default=True)
    descripcion = models.TextField(blank=True, null=True)
    sku = models.CharField(max_length=50, blank=True, null=True, unique=True)

    categoria = models.ForeignKey(
        'Categoria',
        on_delete=models.CASCADE,
        related_name="productos"
    )

    # Video subido desde el ordenador
    video = models.FileField(
        upload_to='productos/videos/',
        blank=True,
        null=True,
        help_text="Sube un archivo de video (mp4, webm, etc.)"
    )

    imagen_principal = models.ImageField(upload_to='productos/', blank=True, null=True)
    imagen_secundaria = models.ImageField(upload_to='productos/', blank=True, null=True)

    def __str__(self):
        return self.nombre

    @property
    def precio_final(self):
        return self.precio_oferta if (self.esta_oferta and self.precio_oferta) else self.precio

    @property
    def hay_stock(self):
        return self.stock > 0

    def clean(self):
        if self.esta_oferta and not self.precio_oferta:
            raise ValidationError("Debes indicar un precio de oferta cuando el producto está en oferta.")
        if self.precio_oferta and self.precio_oferta >= self.precio:
            raise ValidationError("El precio de oferta debe ser menor al precio original.")


# ------------------------
# MODELO DE IMÁGENES EXTRA (antes colores)
# ------------------------
class ImagenExtra(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name="imagenes_extras")
    nombre = models.CharField(max_length=50, blank=True, null=True, help_text="Nombre del color o variante")
    imagen = models.ImageField(upload_to='productos/variantes/')

    def __str__(self):
        return f"{self.producto.nombre} - {self.nombre or 'Sin nombre'}"


# ------------------------
# MODELO DEL CARRITO
# ------------------------
class Carrito(models.Model):
    cliente = models.ForeignKey(User, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    fecha_creado = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        self.subtotal = self.cantidad * self.producto.precio_final
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.cliente.username} - {self.producto.nombre} ({self.cantidad})"




# Inline para mostrar los productos del carrito
class CarritoInline(admin.TabularInline):
    model = Carrito
    extra = 0
    readonly_fields = ('producto', 'cantidad', 'subtotal', 'fecha_creado')

    def mostrar_subtotal(self, obj):
        return obj.subtotal
    mostrar_subtotal.short_description = 'Subtotal'

# Extender el admin de User para agregar el inline
class UserAdmin(BaseUserAdmin):
    inlines = [CarritoInline]

# Registrar
admin.site.unregister(User)
admin.site.register(User, UserAdmin)

class Orden(models.Model):
    TIPOS_PAGO = (
        ('completo', 'Pago Completo'),
        ('parcial', 'Pago Parcial'),
    )

    ESTADOS_ORDEN = (
        ('pendiente', 'Pendiente'),
        ('aceptado', 'Aceptado'),
    )

    cliente = models.ForeignKey(User, on_delete=models.CASCADE)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    comprobante_pago = models.FileField(upload_to='comprobantes/', null=True, blank=True)
    estado = models.CharField(max_length=10, choices=ESTADOS_ORDEN, default='pendiente')
    tipo_pago = models.CharField(max_length=10, choices=TIPOS_PAGO, default='completo')

    def __str__(self):
        return f"Orden #{self.id} - {self.cliente.username}"

    def actualizar_total(self):
        total = sum(item.subtotal for item in self.productos.all())
        self.total = total
        self.save()






class OrdenProducto(models.Model):
    orden = models.ForeignKey(Orden, on_delete=models.CASCADE, related_name="productos")
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    def save(self, *args, **kwargs):
        self.subtotal = self.cantidad * self.producto.precio_final
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.producto.nombre} x{self.cantidad} (Orden {self.orden.id})"


