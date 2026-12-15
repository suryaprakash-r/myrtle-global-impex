from django.contrib import admin
from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "is_active", "sort_order")
    list_editable = ("is_active", "sort_order")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "brand", "category", "pack_size", "is_featured", "is_active")
    list_filter = ("category", "brand", "is_featured", "is_active")
    list_editable = ("is_featured", "is_active")
    search_fields = ("name", "brand", "description")
