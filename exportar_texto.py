import json

# Cargar tu JSON
with open("productos_completo.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Crear archivo de texto plano
with open("productos3.txt", "w", encoding="utf-8") as f:
    f.write("CATEGORÍAS:\n")
    for c in data.get("categorias", []):
        f.write(f"- {c['nombre']}\n")

    f.write("\nPRODUCTOS:\n")
    for p in data.get("productos", []):
        f.write(
            f"- Nombre: {p['nombre']} | Id: {p['id']} | Precio: {p['precio']} Bs | Stock: {p['stock']} | Está en oferta: {'Sí' if p['esta_oferta'] else 'No'} |Precio oferta: {p['precio_oferta'] if p['precio_oferta'] else 'N/A'} | Categoría: {p.get('categoria', 'Sin categoría')} \n"
        )

print("✅ Archivo productos3.txt creado correctamente con precios en Bs.")
