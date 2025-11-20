# products/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('add-sample/', views.add_sample_products, name='add_sample'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
]