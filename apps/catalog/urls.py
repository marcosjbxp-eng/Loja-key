from django.urls import path

from apps.catalog.views import home, product_list, product_detail

app_name = "catalog"

urlpatterns = [
    path("", home, name="home"),
    path("produtos/", product_list, name="product_list"),
    path("produtos/<slug:slug>/", product_detail, name="product_detail"),
]
