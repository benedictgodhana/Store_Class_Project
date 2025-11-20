# products/views.py

from django.shortcuts import render, get_object_or_404
from .models import Product
from django.http import HttpResponse

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/product_detail.html', {'product': product})

def add_sample_products(request):
    # Add sample products logic here
    return render(request, 'products/sample_added.html')