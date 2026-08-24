from django.db import models

# Create your models here.
class Cart(models.Model):
    class Status(models.TextChoices):
        ABANDONED = 'Abandoned', 'Abandoned'
        ACTIVE = 'Active', 'Active'
        CONVERTED = 'Converted', 'Converted'

    cart_id = models.CharField(max_length=100, primary_key=True, unique=True)
    customer = models.ForeignKey('customers.Customer', on_delete=models.CASCADE, to_field='customer_id')
    status = models.CharField(max_length=100, choices=Status.choices)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField()
    # find out what converted_order_id is
    converted_order_id = models.ForeignKey('orders.Order', on_delete=models.CASCADE, null=True, to_field='order_id')

    def __str__(self):
        return self.cart_id

class Cart_items(models.Model):
    cart_item_id = models.CharField(max_length=100, primary_key=True, unique=True)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='cart', to_field='cart_id')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE, to_field='product_id')
    quantity = models.PositiveSmallIntegerField()
    unit_price_snapshot = models.DecimalField(decimal_places=2, max_digits=9) # FIND MORE ABOUT THIS SNAPSHOT
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.cart_item_id
