from rest_framework import serializers
from .models import Order, Order_items

class Order_itemsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order_items
        fields = ['order_item_id', 'order', 'product', 'quantity', 'unit_price', 'line_total']

class OrderSerializer(serializers.ModelSerializer):
    orders = Order_itemsSerializer(read_only=True, many=True)

    class Meta:
        model = Order
        fields = ['order_id', 'customer', 'order_date', 'status',  'payment_method', 'shipping_city',
                  'subtotal', 'tax', 'shipping_fee', 'total', 'orders']