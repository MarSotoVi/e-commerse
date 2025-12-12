
    
  document.addEventListener("DOMContentLoaded", function() {

      // --- Mostrar/Ocultar contraseñas ---
      document.querySelectorAll('.toggle-password').forEach(button => {
          button.addEventListener('click', function() {
              const targetId = this.getAttribute('data-target');
              const input = document.getElementById(targetId);
              const icon = this.querySelector('i');

              if (input.type === "password") {
                  input.type = "text";
                  icon.classList.remove("bi-eye");
                  icon.classList.add("bi-eye-slash");
              } else {
                  input.type = "password";
                  icon.classList.remove("bi-eye-slash");
                  icon.classList.add("bi-eye");
              }
          });
      });

      // --- Enviar formulario por AJAX ---
      const form = document.getElementById('register-form');
      const errorDiv = document.getElementById('register-error');

      form.addEventListener('submit', function(event) {
          event.preventDefault(); // No recargar la página

          const formData = new FormData(form);

          fetch(form.action, {
              method: "POST",
              body: formData,
              headers: {
                  'X-Requested-With': 'XMLHttpRequest'
              }
          })
          .then(response => response.json())
          .then(data => {
              if (data.success) {
                  errorDiv.classList.add('d-none');
                  errorDiv.textContent = "";

                  // Mostrar mensaje de éxito (puede ser un alert o un toast)
                  alert(data.message);

                  // Cerrar modal después de éxito
                  const modal = bootstrap.Modal.getInstance(document.getElementById('loginModal'));
                  modal.hide();
                  form.reset();
              } else {
                  // Mostrar error
                  errorDiv.textContent = data.error;
                  errorDiv.classList.remove('d-none');
              }
          })
          .catch(error => {
              console.error("Error:", error);
              errorDiv.textContent = "Hubo un problema";
              errorDiv.classList.remove('d-none');
          });
      });

  });


  document.addEventListener("DOMContentLoaded", function() {
      // === LOGIN ===
      const loginForm = document.getElementById('login-form');
      const loginErrorDiv = document.getElementById('login-error');

      loginForm.addEventListener('submit', function(event) {
          event.preventDefault(); // Evita que se recargue la página

          const formData = new FormData(loginForm);

          fetch(loginForm.action, {
              method: "POST",
              body: formData,
              headers: {
                  'X-Requested-With': 'XMLHttpRequest',
                  'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
              },
              credentials: 'same-origin'
          })
          .then(response => response.json())
          .then(data => {
              if (data.success) {
                  loginErrorDiv.classList.add('d-none');
                  loginErrorDiv.textContent = "";

                  // Cerrar modal
                  const modal = bootstrap.Modal.getInstance(document.getElementById('loginModal'));
                  modal.hide();

                  // Recargar página o redirigir
                  location.reload();
              } else {
                  //  Mostrar error
                  loginErrorDiv.textContent = data.error;
                  loginErrorDiv.classList.remove('d-none');
                  setTimeout(() => {
                      loginErrorDiv.classList.add('d-none');
                      loginErrorDiv.textContent = "";
                  }, 2000);
              }
          })
          .catch(error => {
              console.error("Error en login:", error);
              loginErrorDiv.textContent = "Hubo un problema con el inicio de sesión. Intenta de nuevo.";
              loginErrorDiv.classList.remove('d-none');
              setTimeout(() => {
                  loginErrorDiv.classList.add('d-none');
                  loginErrorDiv.textContent = "";
              }, 2000);
          });
      });
  });

 