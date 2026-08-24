from django.db import models

# Create your models here.
class Financial(models.Model):
    class Status(models.TextChoices):
        DELIVERED = 'Delivered', 'Delivered'
        SHIPPED = 'Shipped', 'Shipped'
        CANCELLED = 'Cancelled', 'Cancelled'
        PROCESSING = 'Processing', 'Processing'

    financial_id = models.CharField(max_length=100, primary_key=True, unique=True)
    order = models.ForeignKey('orders.Order', on_delete=models.CASCADE, to_field='order_id')
    customer = models.ForeignKey('customers.Customer', on_delete=models.CASCADE, to_field='customer_id')
    order_date = models.DateField()
    status = models.CharField(max_length=100, choices=Status.choices)
    revenue = models.DecimalField(max_digits=9, decimal_places=2)
    tax = models.DecimalField(max_digits=9, decimal_places=2)
    shipping_fee = models.DecimalField(max_digits=9, decimal_places=2)
    total = models.DecimalField(max_digits=9, decimal_places=2)
    cost_of_goods_sold = models.DecimalField(max_digits=9, decimal_places=2)
    gross_profit = models.DecimalField(max_digits=9, decimal_places=2)
    gross_margin_percent = models.FloatField()

    def __str__(self):
        return self.financial_id