import os
import django
import json

# Configuración de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecomerce.settings')  # Ajusta el nombre si tu settings.py es otro
django.setup()

from app.productos.models import Producto, Categoria

# Estructura para exportar
data = {
    "categorias": [],
    "productos": []
}

# ---------------------------
# Categorías
# ---------------------------
for c in Categoria.objects.all():
    data["categorias"].append({
        "id": c.id,
        "nombre": c.nombre,
        "semanal": c.semanal,
        "imagen": c.imagen.url if c.imagen else None,
        "padre": c.padre.nombre if c.padre else None
    })

# ---------------------------
# Productos
# ---------------------------
for p in Producto.objects.all():
    data["productos"].append({
        "id": p.id,
        "nombre": p.nombre,
        "precio": float(p.precio),
        "esta_oferta": p.esta_oferta,
        "precio_oferta": float(p.precio_oferta) if p.precio_oferta else None,
        "favorito": p.favorito,
        "stock": p.stock,
        "estado": p.estado,
        "descripcion": p.descripcion,
        "sku": p.sku,
        "categoria": p.categoria.nombre if p.categoria else None,
        "imagen_principal": p.imagen_principal.url if p.imagen_principal else None,
        "imagen_secundaria": p.imagen_secundaria.url if p.imagen_secundaria else None,
        "video": p.video.url if p.video else None
    })

# Guardar en JSON
with open('productos_completo.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print("✅ productos_completo.json creado correctamente.")
