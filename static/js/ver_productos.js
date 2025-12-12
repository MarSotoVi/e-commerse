document.addEventListener("DOMContentLoaded", function () {
  var gridElem = document.querySelector('.grid');
  var searchInput = document.getElementById('search-input');

  if (gridElem) {
    var grid = new Isotope(gridElem, {
      itemSelector: '.game-item',
      layoutMode: 'fitRows'
    });

    searchInput.addEventListener('input', function () {
      var filterValue = this.value.toLowerCase();

      grid.arrange({
        filter: function () {
          const name = (this.dataset.name || '').toLowerCase();
          const desc = (this.dataset.desc || '').toLowerCase();
          const price = String(this.dataset.price || '').toLowerCase();
          const priceOferta = String(this.dataset.priceOferta || '').toLowerCase();

          return name.includes(filterValue) ||
                 desc.includes(filterValue) ||
                 price.includes(filterValue) ||
                 priceOferta.includes(filterValue);
        }
      });
    });
  }
});