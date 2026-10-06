from django.contrib import admin
from products.models import ProductCategory, Product, ProductImage

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'display_order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'is_featured', 'is_active', 'display_order']
    list_filter = ['category', 'is_featured', 'is_active']
    search_fields = ['name', 'short_description', 'oem_platforms', 'tier1_customer', 'applications']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline]
