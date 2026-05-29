from django.contrib.auth.models import AbstractUser
from django.db import models



class Login(AbstractUser):
    is_seller = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=False)

class Customer(models.Model):
    user = models.OneToOneField(Login,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=10)
    address = models.TextField()


class Seller(models.Model):
    user = models.OneToOneField(Login,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.IntegerField()

class Product(models.Model):
    user = models.ForeignKey(Seller,on_delete=models.CASCADE)
    pdt_name = models.CharField(max_length=100)
    price = models.IntegerField()
    stock_quantity = models.IntegerField()
    image_url = models.URLField(max_length=500, blank=True, null=True)