from django.contrib import admin
from .models import Cart, Cart_items

# Register your models here.
class CartAdmin(admin.ModelAdmin):
    list_display = ['cart_id', 'customer', 'created_at', 'updated_at', 'converted_order_id']
    ordering = ['created_at']
    list_filter = ['status']
    list_per_page = 10

class Cart_itemsAdmin(admin.ModelAdmin):
    list_display = ['cart_item_id', 'cart', 'product', 'quantity', 'unit_price_snapshot', 'added_at']
    ordering = ['cart_item_id']
    list_filter = []
    list_per_page = 10


admin.site.register(Cart, CartAdmin)
admin.site.register(Cart_items, Cart_itemsAdmin)
