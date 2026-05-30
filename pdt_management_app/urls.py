from django.urls import path

from pdt_management_app import views

urlpatterns = [
    path("product_add", views.product_add, name="product_add"),
    path("product_view", views.product_view, name="product_view"),
#delete
    path("delete_data/<int:id>/", views.delete_data, name="delete_data"),
#update
    path('update_data/<int:id>/', views.update_data, name="update_data"),
    path('customer_add', views.customer_add, name="customer_add"),
    path('seller_add', views.seller_add, name="seller_add"),
    path("",views.login_view,name="login_view"),
    path('admin_view',views.admin_view,name="admin_view"),
    path('customer_view',views.customer_view,name="customer_view"),
    path('seller_view',views.seller_view,name="seller_view"),
    path('seller_product_view',views.seller_product_view,name="seller_product_view"),
    path('customer_product_view',views.customer_product_view,name="customer_product_view"),
    path('viewcustomer',views.view_customer,name="viewcustomer"),
    path('viewseller',views.view_seller,name="view_seller"),
    path('logout_view',views.logout_view,name="logout_view"),
]