
# app/productos/views.py

from django.views.decorators.http import require_POST
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import *
from .forms import *
from django.conf import settings
from django.template.loader import render_to_string
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponseForbidden
try:
    from .filters_options import FILTERS_POR_CATEGORIA
except Exception:
    FILTERS_POR_CATEGORIA = {}
from django.db.models import Q

import json
from openai import OpenAI
from django.conf import settings






def ver_productos(request, id):
    categoria = get_object_or_404(Categoria, id=id)
    subcategorias = categoria.subcategorias.all()
    productos = Producto.objects.filter(categoria=categoria, estado=True)
    # Obtener opciones para esta categoría (keywords, rangos de precio, etc.)
    opciones = FILTERS_POR_CATEGORIA.get(categoria.nombre, {})
    tiene_oferta = opciones.get('oferta', False)

    # Filtrado por keywords recibidas vía GET (?keyword=ni%C3%B1o&keyword=sport)
    keywords = request.GET.getlist('keyword')
    if keywords:
        q = Q()
        for kw in keywords:
            kw = kw.strip()
            if not kw:
                continue
            q |= Q(nombre__icontains=kw) | Q(descripcion__icontains=kw)
        productos = productos.filter(q)
    # Filtrado por texto (buscador): ?texto=palabra
    texto = request.GET.get('texto') or request.GET.get('nombre')
    if texto:
        t = texto.strip()
        if t:
            productos = productos.filter(Q(nombre__icontains=t) | Q(descripcion__icontains=t))

    # ------------------------
    # Paginación simple
    # ------------------------
    try:
        page = int(request.GET.get('page', 1))
        if page < 1:
            page = 1
    except Exception:
        page = 1

    try:
        page_size = int(request.GET.get('page_size', 24))
        if page_size < 1:
            page_size = 24
    except Exception:
        page_size = 24

    start = (page - 1) * page_size
    end = start + page_size
    total = productos.count()
    productos_page = productos.order_by('-fecha_creado')[start:end]
    has_next = end < total
    next_page = page + 1 if has_next else None

    # Si es AJAX (filtros dinámicos), devolvemos solo el fragmento HTML
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        html = render_to_string('productos_list.html', {
            'productos': productos_page,
            'show_load_more': has_next,
            'next_page': next_page,
        })
        return JsonResponse({'html': html, 'has_next': has_next, 'next_page': next_page})

    # Render normal (primera carga)
    return render(request, "ver_productos.html", {
        "categoria": categoria,
        "subcategorias": subcategorias,
        "productos": productos_page,
        "opciones_filtro": opciones,
        "tiene_oferta": tiene_oferta,
        'show_load_more': has_next,
        'next_page': next_page,
    })


# Modal detalle del producto
def detalle_producto_ajax(request, id):
    producto = get_object_or_404(Producto, id=id)
    return render(request, 'detalle_producto_ajax.html', {'producto': producto})

# Modal carrito
def carrito_modal_ajax(request, id):
    # Verificar autenticación
    if not request.user.is_authenticated:
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return HttpResponseForbidden("envía la señal al frontend indicando que algo falló")
        return redirect('index')

    if request.method == 'POST':
        producto = Producto.objects.get(id=id)

        carrito_item, creado = Carrito.objects.get_or_create(
            cliente=request.user,
            producto=producto
        )

        # 🧠 Validar stock antes de incrementar
        if not creado:
            if carrito_item.cantidad < producto.stock:
                carrito_item.cantidad += 1
                carrito_item.save()
            else:
                # Si ya alcanzó el stock, enviamos error al frontend
                return JsonResponse({
                    'ok': False,
                    'error': f'Solo hay {producto.stock} unidades disponibles de {producto.nombre}.'
                }, status=400)
        else:
            # Si es nuevo, verificar que haya stock
            if producto.stock > 0:
                carrito_item.cantidad = 1
                carrito_item.save()
            else:
                return JsonResponse({
                    'ok': False,
                    'error': f'{producto.nombre} está sin stock.'
                }, status=400)

        # Actualizar carrito del modal
        productos_carrito = Carrito.objects.filter(cliente=request.user)
        total_carrito = sum(item.subtotal for item in productos_carrito)

        html_modal = render_to_string(
            'carrito_modal_ajax.html',
            {'productos_carrito': productos_carrito, 'total_carrito': total_carrito},
            request=request
        )
        return JsonResponse({'ok': True, 'html_modal': html_modal})


@csrf_exempt
def carrito_eliminar(request, id):
    if request.method == 'POST':
        item = Carrito.objects.filter(cliente=request.user, producto_id=id).first()
        if item:
            item.delete()

    productos_carrito = Carrito.objects.filter(cliente=request.user)
    total_carrito = float(sum(i.subtotal for i in productos_carrito))
    return JsonResponse({'total_carrito': total_carrito})


def favoritos(request):
    # lógica para mostrar productos favoritos
    return render(request, 'favoritos.html')

def ver_carrito(request):
    # Usuario no autenticado
    if not request.user.is_authenticated:
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'error': 'Debe iniciar sesión para ver su carrito.'}, status=403)
        else:
            return redirect('index')

    productos_carrito = Carrito.objects.filter(cliente=request.user)

    total_carrito = sum(item.subtotal for item in productos_carrito)

    # Si es petición AJAX (desde modal)
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        html = render_to_string('ver_carrito.html', {
            'productos_carrito': productos_carrito,
            'total_carrito': total_carrito
        }, request=request)
        return JsonResponse({'html_carrito': html})

    # Petición normal → renderiza página completa
    return render(request, 'ver_carrito.html', {
        'productos_carrito': productos_carrito,
        'total_carrito': total_carrito
    })


def pedir(request):
    carrito_items = Carrito.objects.filter(cliente=request.user)
    total_carrito = sum(item.subtotal for item in carrito_items)
    form = OrdenForm()
    
    # Solo muestra el modal con resumen y formulario vacío
    return render(request, "pedir.html", {
        "productos_carrito": carrito_items,
        "total_carrito": total_carrito,
        "form": form,
        "usuario": request.user
    })
@require_POST
def actualizar_cantidad_carrito(request, producto_id):

    cantidad = int(request.POST.get('cantidad', 1))
    if cantidad < 1:
        cantidad = 1

    # Buscar producto e ítem del carrito (sabemos que existen)
    producto = Producto.objects.get(id=producto_id)
    item = Carrito.objects.get(cliente=request.user, producto=producto)

    # ✅ Validar stock disponible
    if cantidad > producto.stock:
        return JsonResponse({
            'ok': False,
            'error': f'Solo hay {producto.stock} unidades disponibles de {producto.nombre}.'
        }, status=400)

    # Actualizar cantidad
    item.cantidad = cantidad
    item.save()

    # Recalcular total del carrito
    productos_carrito = Carrito.objects.filter(cliente=request.user)
    total_carrito = sum(i.subtotal for i in productos_carrito)

    return JsonResponse({
        'ok': True,
        'subtotal': item.subtotal,
        'total_carrito': total_carrito
    })

    


def pagar(request):
    carrito_items = Carrito.objects.filter(cliente=request.user)
    total_carrito = sum(item.subtotal for item in carrito_items)

    if request.method == "POST":
        form = OrdenForm(request.POST, request.FILES)
        if form.is_valid():
            orden = form.save(commit=False)
            orden.cliente = request.user

            # ✅ Asignar el tipo de pago antes de guardar
            orden.tipo_pago = form.cleaned_data['tipo_pago']

            orden.save()

            for item in carrito_items:
                OrdenProducto.objects.create(
                    orden=orden,
                    producto=item.producto,
                    cantidad=item.cantidad
                )

            orden.actualizar_total()
            carrito_items.delete()
            return redirect('productos_comprados')  # la página de historial
    else:
        return redirect('pedir')




def productos_comprados(request):
    # Si el usuario NO está autenticado
    if not request.user.is_authenticated:
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'error': 'Debe iniciar sesión para ver sus compras.'}, status=403)
        else:
            return redirect('index')

    # Si está logueado, mostramos sus órdenes
    ordenes = Orden.objects.filter(cliente=request.user).order_by('-fecha_creacion')
    return render(request, "productos_comprados.html", {"ordenes": ordenes})




client = OpenAI(api_key=settings.OPENAI_API_KEY)

@csrf_exempt
def chat_producto(request):
    if request.method == "POST":
        data = json.loads(request.body)
        mensaje = data.get("mensaje")
        producto_id = data.get("producto_id")

        # Obtenemos el producto
        producto = Producto.objects.get(id=producto_id)

        #
        prompt = f"""
        Eres un experto en productos de una tienda online. 
        si el usuario te pregunta por algun detalle, respondele en base a todo sobre este producto de forma amigable y útil:
        Nombre: {producto.nombre}
        Precio: {producto.precio}
        Precio en oferta: {producto.precio_oferta if producto.esta_oferta else 'N/A'}
        Descripción: {producto.descripcion}
        Stock: {producto.stock}

        Si el usuario indica que comprara el producto, o si lo agregara al product al carrito o que seguira viendo el producto,  debes ser amable, indicar gracias y simplemente despedirte. 

        Responde a la siguiente pregunta del usuario: {mensaje}
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )

        respuesta_ia = response.choices[0].message.content
        return JsonResponse({"respuesta": respuesta_ia})