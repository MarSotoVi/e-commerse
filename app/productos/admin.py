from django.contrib import admin
from .models import *

from django.contrib import admin
#from .models import Producto, Categoria, Carrito, ImagenExtra, Orden, OrdenProducto

# -----------------------
# Inline de ImagenExtra
# -----------------------
class ImagenExtraInline(admin.TabularInline):
    model = ImagenExtra
    extra = 1  # Cuántos campos extra mostrar por defecto
    fields = ('nombre', 'imagen')

# -----------------------
# Admin de Producto
# -----------------------
@admin.register(Producto)

class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre','id','precio', 'esta_oferta', 'precio_oferta','precio_final', 'stock','favorito', 'estado','categoria')
    list_editable = ('categoria',)
    search_fields = ('id','nombre','precio')
    list_filter = ('esta_oferta', 'estado', 'categoria')
    inlines = [ImagenExtraInline]  # Aquí agregamos el inline

# Registrar Categoría
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'id', 'padre', 'semanal', 'mostrar_productos')
    search_fields = ('nombre',)

    def mostrar_productos(self, obj):
        # Unir los nombres de todos los productos de esta categoría
        return ", ".join([p.nombre for p in obj.productos.all()[:5]]) or "Sin productos"
    mostrar_productos.short_description = "Productos"


# Registrar Carrito
@admin.register(Carrito)
class CarritoAdmin(admin.ModelAdmin):
    list_display = ('id','cliente', 'producto', 'cantidad', 'subtotal', 'fecha_creado')
    search_fields = ('cliente__username', 'producto__nombre')
    list_filter = ('cliente', 'fecha_creado', 'producto__categoria', 'producto__esta_oferta')
    list_editable = ('cantidad',)
    ordering = ('-fecha_creado',)

    def subtotal(self, obj):
        return obj.subtotal
    subtotal.short_description = "Subtotal"


class OrdenProductoInline(admin.TabularInline):
    model = OrdenProducto
    extra = 1

@admin.register(Orden)
class OrdenAdmin(admin.ModelAdmin):
    list_display = ("id", "cliente", "fecha_creacion", "total", "tipo_pago", "comprobante_pago", "estado")
    list_filter = ("estado", "fecha_creacion")
    inlines = [OrdenProductoInline]

@admin.register(OrdenProducto)
class OrdenProductoAdmin(admin.ModelAdmin):
    list_display = ("orden", "producto", "cantidad", "subtotal")
