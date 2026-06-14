from django.contrib import admin

from apps.catalog.models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "stock", "active", "created_at"]
    list_filter = ["active", "category"]
    list_editable = ["price", "stock", "active"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name", "description"]
    readonly_fields = ["created_at", "updated_at"]
