from django.contrib import admin
from .models import Product, ProductImage, Category, Supplier
from django.utils.html import format_html
from django.conf import settings

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display = ['product_id', 'product_name', 'category', 'supplier', 'brand',  'price',
                    'cost_price','stock_quantity',  'is_active']
    ordering = ['category']
    list_filter = ['brand']
    list_per_page = 10

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['category_id', 'category_name',  'description']
    ordering = []
    list_filter = []
    list_per_page = 10

class SupplierAdmin(admin.ModelAdmin):
    list_display = ['supplier_id', 'supplier_name', 'contact_name', 'email', 'phone', 'city', 'country']
    ordering = []
    list_filter = []
    list_per_page = 10

class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'image_path', 'sort_order', 'is_primary', 'source_split', 'thumbnail']
    ordering = []
    list_filter = []
    readonly_fields = ['image_preview']
    list_per_page = 10

    def thumbnail(self, obj):
        if obj.image_path:
            url = f"{settings.MEDIA_URL}{obj.image_path}"
            return format_html('<img src="{}" width="50" height="50" style="object-fit:cover; border-radius:4px;" />', url)
        return '—'
    thumbnail.short_description = 'Image'

    def image_preview(self, obj):
        if obj.image_path:
            url = f"{settings.MEDIA_URL}{obj.image_path}"
            return format_html('<img src="{}" width="200" style="border-radius:8px;" />', url)
        return 'No image'
    image_preview.short_description = 'Preview'



admin.site.register(Product, ProductAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Supplier, SupplierAdmin)
admin.site.register(ProductImage, ProductImageAdmin)

