# archivo: exportar_csv.py
import csv
import os
import django

# --- Configuración Django para usar el script fuera de manage.py shell ---
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecomerce.settings')  # Cambia 'ecomerce' por tu proyecto
django.setup()

from app.productos.models import Producto, Categoria

# ---------------------------
# Exportar categorías
# ---------------------------
with open('categorias.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['id', 'nombre', 'semanal', 'imagen', 'padre'])
    for c in Categoria.objects.all():
        writer.writerow([
            c.id,
            c.nombre,
            c.semanal,
            c.imagen.url if c.imagen else '',
            c.padre.nombre if c.padre else ''
        ])

print("✅ categorias.csv creado correctamente.")

# ---------------------------
# Exportar productos
# ---------------------------
with open('productos.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow([
        'id', 'nombre', 'precio', 'esta_oferta', 'precio_oferta', 'favorito',
        'stock', 'estado', 'descripcion', 'sku', 'categoria', 
        'imagen_principal', 'imagen_secundaria', 'video'
    ])
    for p in Producto.objects.all():
        writer.writerow([
            p.id,
            p.nombre,
            p.precio,
            p.esta_oferta,
            p.precio_oferta if p.precio_oferta else '',
            p.favorito,
            p.stock,
            p.estado,
            p.descripcion if p.descripcion else '',
            p.sku if p.sku else '',
            p.categoria.nombre if p.categoria else '',
            p.imagen_principal.url if p.imagen_principal else '',
            p.imagen_secundaria.url if p.imagen_secundaria else '',
            p.video.url if p.video else ''
        ])

print("✅ productos.csv creado correctamente.")
