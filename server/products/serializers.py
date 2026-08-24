from rest_framework import serializers
from .models import Product, Category, Supplier, ProductImage

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_id', 'category_name', 'description']

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = ['supplier_id', 'supplier_name', 'contact_name', 'email', 'phone',
                  'city', 'country']

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['product', 'image_path', 'sort_order', 'is_primary', 'source_split']

class ProductSerializer(serializers.ModelSerializer):
    image_url = ProductImageSerializer(source='images', many=True)
    
    class Meta:
        model = Product
        fields = ['product_id', 'sku', 'product_name', 'category', 'supplier', 'brand', 'price', 'cost_price',
                 'stock_quantity', 'reorder_level', 'weight_kg', 'description', 'is_active',  'image_url']