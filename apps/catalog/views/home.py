from django.shortcuts import render

from apps.catalog.models import Category, Product


def home(request):
    featured_products = Product.objects.filter(active=True)[:8]
    categories = Category.objects.all()
    return render(request, "catalog/home.html", {
        "featured_products": featured_products,
        "categories": categories,
    })
