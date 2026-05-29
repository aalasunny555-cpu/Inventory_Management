from django import forms
from django.contrib.auth.forms import UserCreationForm

from pdt_management_app.models import Product, Customer, Seller, Login


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ('__all__')
        exclude = ('user',)

class LoginForm(UserCreationForm):
    username = forms.CharField()
    password1 = forms.CharField(label="password",widget=forms.PasswordInput)
    password2 = forms.CharField(label="confirm password",widget=forms.PasswordInput)

    class Meta:
        model = Login
        fields = ('username','password1','password2',)


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ('name',
                  'email',
                  'phone',
                  'address'
        )

class SellerForm(forms.ModelForm):
    class Meta:
        model = Seller
        fields = ('name',
                  'email',
                  'phone',
        )

