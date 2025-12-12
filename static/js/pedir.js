document.addEventListener('DOMContentLoaded', function() {
    const btnPedir = document.getElementById('btn-pedir');

    if (btnPedir) {
        btnPedir.addEventListener('click', function() {
            const urlPagar = btnPedir.dataset.url;

            fetch(urlPagar)
            .then(response => response.text())
            .then(html => {
                document.getElementById('contenidoPedirModal').innerHTML = html;

                var pagoModal = new bootstrap.Modal(document.getElementById('pagoModal'));
                pagoModal.show();
            })
            .catch(error => console.error('Error cargando el modal de pago:', error));
        });
    }
});


// Botón WhatsApp solo lee los valores de la tabla (ya calculados en backend)
document.addEventListener('click', function(event) {
    if (event.target.closest('#btn-whatsapp-pedido')) {
        event.preventDefault();

        let mensaje = "Hola, quiero hacer mi pedido de productos:\n\n";
        let totalFinal = 0;

        // Leemos directamente la tabla que Django ya llenó
        const filas = document.querySelectorAll('#contenidoPedirModal tbody tr');
        filas.forEach((fila, index) => {
            const nombre = fila.children[0].innerText;
            const cantidad = fila.children[1].innerText;
            const precio = fila.children[2].innerText.replace('Bs ', '');
            const subtotal = fila.children[3].innerText.replace('Bs ', '');
            totalFinal += parseFloat(subtotal);

            mensaje += `${index + 1}.- ${nombre} | cant ${cantidad} | precio ${precio} | total ${subtotal}\n`;
        });

        mensaje += `\nPrecio final: ${totalFinal} Bs\n\nNotas:\n`;

        const url = `https://wa.me/59164891051?text=${encodeURIComponent(mensaje)}`;
        window.open(url, '_blank');
    }
});

document.addEventListener('DOMContentLoaded', function() {
    const inputComprobante = document.getElementById('id_comprobante_pago');
    const btnConfirmar = document.querySelector('button[type="submit"]');

    btnConfirmar.disabled = true;

    inputComprobante.addEventListener('change', function() {
        btnConfirmar.disabled = !inputComprobante.files.length;
    });
});
