from django.db import models

# Create your models here.
class Category(models.Model):
    category_id = models.CharField(max_length=100, primary_key=True, unique=True)
    category_name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.category_name


class Supplier(models.Model):
    supplier_id = models.CharField(max_length=100, primary_key=True, unique=True)
    supplier_name = models.CharField(max_length=150)
    contact_name = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    city = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.supplier_name


class Product(models.Model):
    product_id = models.CharField(max_length=100, primary_key=True, unique=True)
    sku = models.CharField(max_length=30, unique=True)
    product_name = models.CharField(max_length=150)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products", to_field='category_id')
    supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, related_name="products", to_field='supplier_id')
    brand = models.CharField(max_length=100, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cost_price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField(default=0)
    reorder_level = models.PositiveIntegerField(default=0)
    weight_kg = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.product_name


class ProductImage(models.Model):
    image_id = models.CharField(max_length=100, primary_key=True, unique=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images", to_field='product_id')
    image_path = models.CharField(max_length=255, blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=1)
    is_primary = models.BooleanField(default=False)
    source_split = models.CharField(max_length=20, blank=True) 

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        return f"{self.product.product_name} {self.sort_order}"