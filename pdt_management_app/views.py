from django.http import HttpResponse
from django.shortcuts import render, redirect

from pdt_management_app import form
from pdt_management_app.form import ProductForm
from pdt_management_app.models import Product


# Create your views here.



def helloworld(request):
    return render(request, "hello.html")

def product_add(request):
    form = ProductForm()
    if request.method == "POST":
        form_data= ProductForm(request.POST)
        if form_data.is_valid():
            form_data.save()
    return render(request, "product_add.html", {"product_form":form})


def product_view(request):
    data=Product.objects.all()
    print(data)
    return render(request, 'product_view.html',{"data":data})

def delete_data(request,id):
    obj=Product.objects.get(id=id)
    obj.delete()
    return redirect('product_view')

def update_data(request,id):
    obj=Product.objects.get(id=id)
    form=ProductForm(request.POST , instance=obj)
    if  request.method == "POST":
        form_data = ProductForm(request.POST,instance=obj)
        if form_data.is_valid():
           form_data.save()
           return redirect('product_view')
    return render(request, 'product_update.html',{"form":form})