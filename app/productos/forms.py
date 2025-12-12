from django import forms
from .models import *

class OrdenForm(forms.ModelForm):
    class Meta:
        model = Orden
        fields = ['comprobante_pago', 'tipo_pago']

    comprobante_pago = forms.FileField(
        label="Adjuntar comprobante de pago",
        required=True
    )

    tipo_pago = forms.ChoiceField(
        choices=Orden.TIPOS_PAGO,
        widget=forms.RadioSelect,
        label="Tipo de pago"
    )
    tipo_pago.widget.attrs.update({'class': 'form-check-input'})