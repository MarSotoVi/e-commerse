// Abrir modal (al añadir producto desde las cards)
function abrirCarritoModal(productoId) {
  const url = `/carrito/${productoId}/`;

  $.ajax({
    url: url,
    method: 'POST',
    headers: {
      'X-CSRFToken': $('input[name=csrfmiddlewaretoken]').val()
    },
    success: function (respuesta) {
      // Actualiza el contenido del modal con el nuevo carrito
      $('#contenidoCarritoModal').html(respuesta.html_modal);

      // Muestra el modal (offcanvas)
      const offcanvas = new bootstrap.Offcanvas(document.getElementById('carritoModal'));
      offcanvas.show();
    },
    error: function (xhr) {
      if (xhr.status === 403) {
        const alerta = `
          <div class="alert alert-danger alert-dismissible fade show" role="alert">
            <i class="bi bi-exclamation-triangle-fill"></i>
            Debe iniciar sesión para agregar productos al carrito.
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
          </div>`;
        $('#alert-container').html(alerta);
        setTimeout(() => { $('.alert').alert('close'); }, 3000);
      }
    }
  });
}

