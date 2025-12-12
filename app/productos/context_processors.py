from .models import Categoria

def categorias_processor(request):
    return {
        'categorias': Categoria.objects.filter(padre__isnull=True)  # Solo categorías principales
    }
