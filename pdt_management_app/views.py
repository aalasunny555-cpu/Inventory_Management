from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from django.shortcuts import render, redirect

from pdt_management_app import forms
from pdt_management_app.forms import ProductForm

from pdt_management_app.forms import CustomerForm, SellerForm ,LoginForm
from pdt_management_app.models import Product, Seller


# Create your views here.



def helloworld(request):
    return render(request, "hello.html")

def product_add(request):
    print("hi")
    user = request.user
    seller_data = Seller.objects.filter(id=user.id)
    print(seller_data)
    print(user)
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

def customer_add(request):
    form1 = LoginForm()
    form2 = CustomerForm()

    if request.method == "POST":
        form1 = LoginForm(request.POST)
        form2 = CustomerForm(request.POST)
        if form1.is_valid() and form2.is_valid():
            obj1 = form1.save(commit=False)
            obj1.is_customer=True
            obj1.save()

            obj2 = form2.save(commit=False)
            obj2.user = obj1
            obj2.save()
            print("registration successfull")
            # return redirect('#')

    return render(request,'register.html',{'form1': form1, 'form2':form2})



def seller_add(request):

    form1 = LoginForm()

    form2 = SellerForm()

    if request.method == "POST":
        form1 = LoginForm(request.POST)
        form2 = SellerForm(request.POST)
        if form1.is_valid() and form2.is_valid():

            obj1 = form1.save(commit=False)
            obj1.is_seller=True
            obj1.save()

            obj2 = form2.save(commit=False)
            obj2.user = obj1
            obj2.save()
            print("registration successfull")

    return render(request,'seller_reg.html',{'form1': form1, 'form2':form2})







def login_view(request):
    if request.method == "POST":
        username = request.POST.get("uname")
        print(username)

        password = request.POST.get("pass")
        print(password)
        user =  authenticate(request, username=username, password=password)
        if user is not None:
            login(request,user)
            if user.is_staff:
                print('admin')
                return redirect('')
            elif user.is_seller:
                print("seller")
                return redirect('seller_add')
            elif user.is_customer:
                print("customer")
                return redirect('customer_add')
        else:
                messages.info(request,'Invalid credentials')
    return render(request,'login_page.html')

def admin_view(request):
    return render(request,'admin_base.html')

def seller_view(request):
    return render(request,'seller_base.html')

def customer_view(request):
    return render(request,'customer_base.html')