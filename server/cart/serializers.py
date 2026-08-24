from rest_framework import serializers
from .models import Cart, Cart_items

class Cart_itemsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart_items
        fields = ['cart_item_id', 'cart', 'product', 'quantity', 'unit_price_snapshot', 'added_at']

class CartSerializer(serializers.ModelSerializer):
    cart = Cart_itemsSerializer(read_only=True, many=True)

    class Meta:
        model = Cart
        fields = ['cart_id', 'customer', 'status', 'created_at', 'updated_at', 'converted_order_id', 'cart']