
from django.db import models

class Product(models.Model):
    pdt_name = models.CharField(max_length=100)
    price = models.IntegerField()
    stock_quantity = models.IntegerField()

