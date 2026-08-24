from django.db import models

# Create your models here.
class Order(models.Model):
    class Status(models.TextChoices):
        DELIVERED = 'delivered', 'Delivered'
        SHIPPED = 'shipped', 'Shipped'
        PROCESSING = 'processing', 'Processing'
        CANCELLED = 'cancelled', 'Cancelled'

    class PaymentMethod(models.TextChoices):
        CASH_ON_DELIVERY = 'Cash on Delivery', 'Cash on Delivery'
        PAYPAL = 'PayPal', 'PayPal'
        M_PESA = 'M-Pesa', 'M-Pesa'
        MASTERCARD = 'Mastercard', 'Mastercard'
        VISA_CARD = 'Visa Card', 'Visa Card'

    order_id = models.CharField(max_length=100, primary_key=True, unique=True)
    customer = models.ForeignKey('customers.Customer', on_delete=models.CASCADE, to_field='customer_id')
    order_date = models.DateField()
    status = models.CharField(max_length=100, choices=Status.choices)
    payment_method = models.CharField(max_length=100, choices=PaymentMethod.choices)
    shipping_city = models.CharField(max_length=100)
    subtotal = models.DecimalField(max_digits=9, decimal_places=2)
    tax = models.DecimalField(max_digits=9, decimal_places=2)
    shipping_fee = models.DecimalField(max_digits=9, decimal_places=2)
    total = models.DecimalField(max_digits=9, decimal_places=2)

    def __str__(self):
        return f"{self.order_id} {self.customer}"


class Order_items(models.Model):
    order_item_id = models.CharField(max_length=100, primary_key=True, unique=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='orders', to_field='order_id')
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE, related_name='orders', to_field='product_id')
    quantity = models.PositiveSmallIntegerField()
    unit_price = models.DecimalField(max_digits=9, decimal_places=2)
    line_total = models.DecimalField(max_digits=9, decimal_places=2)

    def __str__(self):
        return self.order_item_id
