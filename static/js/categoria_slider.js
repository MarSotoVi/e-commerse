
    var swiper = new Swiper(".mySwiper", {
      slidesPerView: 8,       // 4 por fila en escritorio
      spaceBetween: 20,
      navigation: {
        nextEl: ".swiper-button-next",
        prevEl: ".swiper-button-prev",
      },
      breakpoints: {
        320: { slidesPerView: 4 },   // en móvil 3
        768: { slidesPerView: 6 },   // tablet
        1024: { slidesPerView: 8 }   // escritorio grande
      }
    });
 
