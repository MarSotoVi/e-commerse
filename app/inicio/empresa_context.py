# context_processors.py
from .models import *

def empresa_context(request):
    empresa = Empresa.objects.first()
    return {'empresa': empresa}

