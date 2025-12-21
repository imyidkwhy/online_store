from django.contrib import admin
from .models import Category, Product


class AdminProduct(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}


admin.site.register(Category)
admin.site.register(Product, AdminProduct)


