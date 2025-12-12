from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from app.inicio import views

urlpatterns = [
    path("", views.index, name="index"),

    # Login / Logout
    path("login_user/", views.login_view, name="login_user"),
    path("logout/", views.salir, name="logout"),
    path('editar-usuario/', views.editar_usuario, name='editar_usuario'),
    # Registro
    path("registrar/", views.registrar_usuario, name="registrar_usuario"),
    path('nosotros/', views.nosotros, name='nosotros'),

    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)