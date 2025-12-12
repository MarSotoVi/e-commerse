from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.urls import reverse
from django.utils import timezone
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from app.productos.models import *
from app.productos import *
from .models import *
from .forms import *# importa tus forms
from django.shortcuts import render, get_object_or_404
from urllib.parse import urlencode




def index(request):
    
    categorias_semanales = Categoria.objects.filter(semanal=True)

    
    categorias_con_productos = []
    for categoria in categorias_semanales:
        productos = Producto.objects.filter(
            categoria=categoria, estado=True
        )[:4]  
        categorias_con_productos.append({
            'categoria': categoria,
            'productos': productos
        })

    productos_favoritos = Producto.objects.filter(favorito=True)[:2] 
    ofertas = Producto.objects.filter(estado=True).order_by('-fecha_creado')
    productos_oferta = Producto.objects.filter(esta_oferta=True)

    form_login = LoginForm(prefix="login")
    form_registro = RegistroForm()

    productos = Producto.objects.filter(estado=True)
    

    return render(request, "index.html", {
        "now": timezone.now(),
        "ofertas": ofertas,
        "productos_oferta": productos_oferta,
        "form_login": form_login,
        "form_registro": form_registro,
        "categorias_con_productos": categorias_con_productos,
        "productos_favoritos": productos_favoritos,
        "productos": productos,
    })


#Login 
def login_view(request):
    if request.method == "POST":
        username = (
            request.POST.get("login-username") 
            or request.POST.get("username")
        )
        password = (
            request.POST.get("login-password") 
            or request.POST.get("password")
        )

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return JsonResponse({"success": True, "message": "Inicio de sesión exitoso."})
        else:
            return JsonResponse({
                "success": False,
                "error": "Usuario o contraseña incorrectos."
            })

    return JsonResponse({"success": False, "error": "Método no permitido."}, status=405)

# -------------------------------------------------
# Logout
# -------------------------------------------------
def salir(request):
    logout(request)
    return redirect("index")


# -------------------------------------------------
# Registro de usuario
# -------------------------------------------------
def registrar_usuario(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        # --- Validaciones ---
        if password1 != password2:
            return JsonResponse({"success": False, "error": "Las contraseñas no coinciden."})

        if User.objects.filter(username=username).exists():
            return JsonResponse({"success": False, "error": "El usuario ya existe."})

        if User.objects.filter(email=email).exists():
            return JsonResponse({"success": False, "error": "El correo ya está registrado."})

        # --- Crear usuario ---
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1
        )
        login(request, user)
        return JsonResponse({"success": True, "message": "¡Usuario registrado con éxito!"})

    return JsonResponse({"success": False, "error": "Método no permitido."}, status=405)

def nosotros(request):
    return render(request, 'nosotros.html')


@login_required
def editar_usuario(request):
    user = request.user
    if request.method == "POST":
        form = EditarUsuarioForm(request.POST, instance=user)
        if form.is_valid():
            user = form.save(commit=False)
            p1 = form.cleaned_data.get("password1")
            if p1:
                user.set_password(p1)
            user.save()
            messages.success(request, "¡Tu información se actualizó correctamente!")
            return redirect("index")
    else:
        form = EditarUsuarioForm(instance=user)

    return render(request, "editar_informacion.html", {"form": form})

@login_required(login_url="index")  # si no está logueado redirige al index
def editar_usuario(request):
    user = request.user
    if request.method == "POST":
        form = EditarUsuarioForm(request.POST, instance=user)
        if form.is_valid():
            user = form.save(commit=False)
            p1 = form.cleaned_data.get("password1")
            if p1:
                user.set_password(p1)
            user.save()
            logout(request)  # Cierra sesión para que vuelva a loguearse
            return JsonResponse({"success": True, "message": "¡Tu información se actualizó correctamente!"})
        else:
            errors = form.errors.get_json_data()
            mensajes = [e["message"] for field in errors.values() for e in field]
            return JsonResponse({"success": False, "error": " ".join(mensajes)})
    else:
        form = EditarUsuarioForm(instance=user)

    return render(request, "editar_informacion.html", {"form": form})