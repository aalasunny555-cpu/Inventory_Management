from django.urls import path

from pdt_management_app import views

urlpatterns = [
    path("product_add", views.product_add, name="product_add"),
    path("product_view", views.product_view, name="product_view"),
#delete
    path("delete_data/<int:id>/", views.delete_data, name="delete_data"),
#update
    path('update_data/<int:id>/', views.update_data, name="update_data"),
]
