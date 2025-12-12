  //ABRIR CARRITO DEL USUARIO
  $(document).on('click', '#btn-navbar-cart', function (e) {
    e.preventDefault(); // No navegar directamente

    const url = $(this).attr('href');

    $.ajax({
      url: url,
      method: 'GET',
      headers: {
        'X-Requested-With': 'XMLHttpRequest'
      },
      success: function (respuesta) {
        // Si todo está bien, redirigimos al carrito completo
        window.location.href = url;
      },
      error: function (xhr) {
        if (xhr.status === 403) {
          const alerta = `
            <div class="alert alert-danger alert-dismissible fade show" role="alert">
              <i class="bi bi-exclamation-triangle-fill"></i>
              Debe iniciar sesión para ver su carrito.
              <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
          `;
          $('#alert-container').html(alerta);

          // Ocultar automáticamente después de 3 segundos
          setTimeout(() => {
            $('.alert').alert('close');
          }, 3000);
        }
      }
    });
  });

// Actualizar cantidad y total
$(document).on('input', '.cantidad-input', function () {
    const item = $(this).closest('.carrito-item');
    const productoId = item.data('producto-id');
    const cantidad = parseInt($(this).val());
    const maxStock = parseInt($(this).attr('max')); // <-- límite desde el template

    if (cantidad > maxStock) {
        $(this).val(maxStock);
        alert(`Solo hay ${maxStock} unidades disponibles de este producto.`);
        return;
    }

    // Petición AJAX para actualizar la DB
    $.ajax({
        url: `/carrito/actualizar/${productoId}/`,
        method: 'POST',
        data: {
            cantidad: cantidad,
            csrfmiddlewaretoken: $('input[name=csrfmiddlewaretoken]').val()
        },
        success: function(resp) {
            if(resp.ok){
                item.find('.subtotal').text(resp.subtotal.toFixed(2));
                $('#total-estimado').text(resp.total_carrito.toFixed(2));
            }
        },
        error: function() {
            alert("Error al actualizar cantidad en el servidor.");
        }
    });
});


// Quitar producto del carrito
$(document).on('click', '.eliminar-item', function () {
  const item = $(this).closest('.carrito-item');
  const productoId = item.data('producto-id');

  $.ajax({
    url: `/carrito/eliminar/${productoId}/`,
    method: 'POST',
    headers: { 'X-CSRFToken': $('input[name=csrfmiddlewaretoken]').val() },
    success: function (resp) {
      item.remove();
      $('#total-estimado').text(resp.total_carrito.toFixed(2));
    },
    error: function() {
      alert('Error al quitar el producto.');
    }
  });
});