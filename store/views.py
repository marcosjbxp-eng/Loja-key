from django.shortcuts import render, get_object_or_404
from .models import Product, Category


def home(request):
    featured_products = Product.objects.filter(active=True)[:8]
    categories = Category.objects.all()
    return render(request, "store/home.html", {
        "featured_products": featured_products,
        "categories": categories,
    })


def product_list(request):
    products = Product.objects.filter(active=True)
    categories = Category.objects.all()
    category_slug = request.GET.get("categoria")

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    else:
        category = None

    return render(request, "store/product_list.html", {
        "products": products,
        "categories": categories,
        "active_category": category,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, active=True)
    related = Product.objects.filter(
        category=product.category, active=True
    ).exclude(pk=product.pk)[:4]
    return render(request, "store/product_detail.html", {
        "product": product,
        "related_products": related,
    })
