function abrirDetalleModal(productoId) {
    const url = `/producto/${productoId}/`;

    $.ajax({
      url: url,
      method: 'GET',
      success: function (respuesta) {
        $('#contenidoDetalleModal').html(respuesta);
        const modalEl = document.getElementById('detalleProductoModal');
        const modal = new bootstrap.Modal(modalEl);
        modal.show();

        // --- detener video al cerrar ---
        modalEl.addEventListener('hidden.bs.modal', function () {
          const videos = modalEl.querySelectorAll('video');
          videos.forEach(v => {
            v.pause();
            v.currentTime = 0;
            v.muted = true;
          });
        });

        // --- crear botón play/pause centrado ---
        ensureVideoOverlay(modalEl);
      },
      error: function (xhr, status, error) {
        console.error("Error al cargar detalle del producto:", error);
      }
    });
  }

  // helper para poner el botón de play/pause en cada video
  function ensureVideoOverlay(modal) {
    const videos = modal.querySelectorAll('video');
    videos.forEach(video => {
      const container = video.closest('.carousel-item') || video.parentElement;
      if (!container || container.querySelector('.video-overlay-btn')) return;

      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'video-overlay-btn';
      btn.innerHTML = '<i class="bi bi-play-fill"></i>';
      container.appendChild(btn);

      btn.addEventListener('click', e => {
        e.stopPropagation();
        if (video.paused) video.play().catch(()=>{});
        else video.pause();
      });

      video.addEventListener('play', () => btn.innerHTML = '<i class="bi bi-pause-fill"></i>');
      video.addEventListener('pause', () => btn.innerHTML = '<i class="bi bi-play-fill"></i>');
    });
  }
    
  // Actualizar cantidad y total
  $(document).on('input', '.cantidad-input', function () {
    const item = $(this).closest('.carrito-item');
    const precio = parseFloat(item.find('.precio-unitario').text());
    const cantidad = parseInt($(this).val());
    const subtotal = precio * cantidad;

    item.find('.subtotal').text(subtotal.toFixed(2));

    let total = 0;
    $('.subtotal').each(function () {
      total += parseFloat($(this).text());
    });
    $('#total-estimado').text(total.toFixed(2));
  });

  // Quitar producto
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
      error: function () {
        alert('Error al quitar el producto.');
      }
    });
  });