from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt

from pdt_management_app import forms
from pdt_management_app.forms import ProductForm

from pdt_management_app.forms import CustomerForm, SellerForm ,LoginForm
from pdt_management_app.models import Product, Seller, Customer


# Create your views here.



def helloworld(request):
    return render(request, "hello.html")

def product_add(request):
    user = request.user
    seller_data = Seller.objects.get(user=user.id)
    form = ProductForm()
    if request.method == "POST":
        form_data= ProductForm(request.POST)
        if form_data.is_valid():
            obj=form_data.save(commit=False)
            obj.user=seller_data
            obj.save()
    return render(request, "product_add.html", {"product_form":form})


def product_view(request):
    data=Product.objects.all()
    user1 = request.user
    seller_data = Seller.objects.get(user=user1)
    user_products = Product.objects.filter(user=seller_data)
    return render(request, 'product_view.html',{"data":user_products})

def delete_data(request,id):
    obj=Product.objects.get(id=id)
    obj.delete()
    return redirect('product_view')

def update_data(request,id):
    obj=Product.objects.get(id=id)
    form=ProductForm(instance=obj)
    if  request.method == "POST":
        form_data = ProductForm(request.POST,request.FILES,instance=obj)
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






@csrf_exempt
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

                return redirect('admin_view')
            elif user.is_seller:

                return redirect('product_view')
            elif user.is_customer:

                return redirect('customer_product_view')
        else:
                messages.info(request,'Invalid credentials')
    return render(request,'login_page.html')

def admin_view(request):
    return render(request,'admin_base.html')

def seller_view(request):
    return render(request,'product_view.html')

def customer_view(request):
    return render(request,'customer_base.html')

def seller_product_view(request):
    return render(request,'seller_product_view.html')

def customer_product_view(request):
    products = Product.objects.all()
    return render(request, 'customer_product_view.html',{"products":products})

def view_customer(request):
    data = Customer.objects.all()
    print(data)
    return render(request, 'view_customer.html',{"data":data})

def view_seller(request):
    data = Seller.objects.all()
    return render(request, 'view_seller.html',{"data":data})

def logout_view(request):
    logout(request)
    return redirect('login_view')