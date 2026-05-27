from django.contrib import admin

from pdt_management_app import models
from pdt_management_app.models import Product

# Register your models here.
admin.site.register(models.Product)
admin.site.register(models.Login)
admin.site.register(models.Customer)
admin.site.register(models.Seller)