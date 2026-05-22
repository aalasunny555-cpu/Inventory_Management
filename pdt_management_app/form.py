from django.forms import ModelForm

from pdt_management_app.models import Product


class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = ('__all__')