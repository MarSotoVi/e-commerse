// ABRIR SECCIÓN DE PRODUCTOS COMPRADOS
$(document).on('click', '#btn-navbar-orders', function (e) {
  e.preventDefault();

  const url = $(this).attr('href');

  $.ajax({
    url: url,
    method: 'GET',
    headers: {
      'X-Requested-With': 'XMLHttpRequest'
    },
    success: function () {
      // Si todo bien, ir a la página normal
      window.location.href = url;
    },
    error: function (xhr) {
      if (xhr.status === 403) {
        const alerta = `
          <div class="alert alert-danger alert-dismissible fade show" role="alert">
            <i class="bi bi-exclamation-triangle-fill"></i>
            Debe iniciar sesión para ver sus compras.
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
          </div>
        `;
        $('#alert-container').html(alerta);
        setTimeout(() => { $('.alert').alert('close'); }, 3000);
      }
    }
  });
});
