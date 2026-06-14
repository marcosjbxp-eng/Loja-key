from django.shortcuts import render, get_object_or_404

from apps.catalog.models import Category, Product


def product_list(request):
    products = Product.objects.filter(active=True)
    categories = Category.objects.all()
    category_slug = request.GET.get("categoria")

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    else:
        category = None

    return render(request, "catalog/product_list.html", {
        "products": products,
        "categories": categories,
        "active_category": category,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, active=True)
    related = Product.objects.filter(
        category=product.category, active=True
    ).exclude(pk=product.pk)[:4]
    return render(request, "catalog/product_detail.html", {
        "product": product,
        "related_products": related,
    })
