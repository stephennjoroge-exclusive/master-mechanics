from django.contrib import admin
from .models import Order, Order_items

# Register your models here.
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_id', 'customer', 'order_date', 'payment_method', 'shipping_city',
                    'subtotal', 'total']
    ordering = ['order_date']
    list_filter = ['status']
    list_per_page = 10

class Order_itemsAdmin(admin.ModelAdmin):
    list_display = ['order_item_id', 'order', 'product', 'quantity', 'unit_price', 'line_total']
    ordering = ['order_item_id']
    list_filter = []
    list_per_page = 10


admin.site.register(Order, OrderAdmin)
admin.site.register(Order_items, Order_itemsAdmin)
