# app/productos/urls.py
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views



urlpatterns = [
    path('mi-carrito/', views.ver_carrito, name='ver_carrito'),
    #path('ver_carrito_user/', views.ver_carrito_user, name='ver_carrito_user'),
    path('favoritos/', views.favoritos, name='favoritos'),
    path('producto/<int:id>/', views.detalle_producto_ajax, name='detalle_producto_ajax'),
    path('carrito/<int:id>/', views.carrito_modal_ajax, name='carrito'),
    path('carrito/eliminar/<int:id>/', views.carrito_eliminar, name='carrito_eliminar'),
    path('carrito/actualizar/<int:producto_id>/', views.actualizar_cantidad_carrito, name='actualizar_carrito'),
    path('ver_productos/<int:id>/', views.ver_productos, name='ver_productos'),
    path('pedir/', views.pedir, name='pedir_compra'),
    path('pagar/', views.pagar, name='pagar'),
    path('productos-comprados/', views.productos_comprados, name='productos_comprados'),


  
    path('chat_producto/', views.chat_producto, name='chat_producto'),
  
  
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
