import json
from django.utils import timezone
from datetime import timedelta
from django.shortcuts import get_object_or_404
from django.shortcuts import render
from django.http import HttpResponse
from .models import Product
from .forms import ProductForm


def index(request):
    time_threshold = timezone.now() - timedelta(minutes=10)
    Product.objects.filter(
        is_permanent=False, created_at__lt=time_threshold).delete()
    search_query = request.GET.get("search", "")
    if search_query:
        products = Product.objects.filter(title__icontains=search_query)
    else:
        products = Product.objects.all()
    return render(request, "shop/products.html", {"products": products})

def single_product(request, slug):
    product = get_object_or_404(Product, slug__iexact=slug)
    return render(request, "shop/single_product.html", {"product": product})


def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            return HttpResponse(
                status=204,
                headers={
                    'HX-Trigger': json.dumps({
                        "productListChanged": None,
                        "showMessage": f"{product.title} added."
                    })
                })
    else:
        form = ProductForm()
    return render(request, "shop/product_form.html", {"form": form})


def buy_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "shop/success_form.html", {"product": product})
