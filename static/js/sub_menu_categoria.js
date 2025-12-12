
document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('.dropdown-submenu > a').forEach(function(el){
    el.addEventListener('click', function(e){
      e.preventDefault();
      e.stopPropagation();
      const submenu = el.nextElementSibling;
      if(submenu) submenu.classList.toggle('show');
    });
  });

  // Cerrar submenús al click fuera
  document.addEventListener('click', function(){
    document.querySelectorAll('.dropdown-submenu .dropdown-menu.show').forEach(function(sm){
      sm.classList.remove('show');
    });
  });
});
