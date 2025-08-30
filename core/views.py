from django.shortcuts import render, redirect, get_object_or_404
from .models import Product

def main(request):
    products = Product.objects.all().order_by('-created_at')
    
    latest_products = Product.objects.all().order_by('-created_at')

    context = {
        'products': products,
        'latest_products': latest_products,
    }
    return render(request, 'index.html', context)


def shop_page(request):
    return render(request, "shop.html")

    
def product_details(request, slug):
    product = Product.objects.get(slug=slug)
    suggest_products = Product.objects.exclude(pk=product.pk)
    context = {
        'product' : product,
        'suggesions' : suggest_products,
    }
    return render(request, "product-details.html", context)

