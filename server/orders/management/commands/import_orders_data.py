from django.core.management.base import BaseCommand
from orders.models import Order, Order_items
from customers.models import Customer
from products.models import Product
import pandas as pd
import os

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        order_file = 'data/orders.csv'
        order_items_file = 'data/order_items.csv'

        if os.path.exists(order_file):
            self.stdout.write(self.style.SUCCESS(f"{len(order_file)} rows found..."))

        if os.path.exists(order_items_file):
            self.stdout.write(self.style.SUCCESS(f"{len(order_items_file)} rows found..."))

        try:
            order_df = pd.read_csv(order_file)
            order_items_df = pd.read_csv(order_items_file)
            df = order_df.merge(order_items_df, on='order_id')

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error: {e}"))
            return

        imported_rows = 0
        for _, row in df.iterrows():
            try:
                try:
                    customer = Customer.objects.get(customer_id=row['customer_id'])
                except Customer.DoesNotExist:
                    self.stdout.write(self.style.ERROR(f"Customer does not exist: {row['customer_id']}"))
                    continue

                order, order_created = Order.objects.get_or_create(
                    order_id=row['order_id'],
                    defaults={
                        'customer': customer,
                        'order_date':row['order_date'],
                        'status':row['status'],
                        'payment_method':row['payment_method'],
                        'shipping_city':row['shipping_city'],
                        'subtotal':row['subtotal'],
                        'tax':row['tax'],
                        'shipping_fee':row['shipping_fee'],
                        'total':row['total'],
                    }
                )
                order_status = 'Order Created: ' if order_created else 'Order Already Exists: '
                self.stdout.write(self.style.SUCCESS(f'{order_status} - {row['order_id']} - {customer} - {row['payment_method']}'))

                try:
                    product = Product.objects.get(product_id=row['product_id'])
                except Product.DoesNotExist:
                    self.stdout.write(self.style.ERROR(f"Product does not exist: {row['product_id']}"))
                    continue
                
                order_items, order_items_created = Order_items.objects.get_or_create(
                    order_item_id = row['order_item_id'],
                    defaults={
                        'order': order,
                        'product': product,
                        'quantity': row['quantity'],
                        'unit_price': row['unit_price'],
                        'line_total': row['line_total'],
                    }
                )
                imported_rows += 1
                order_items_status = 'Order Items Created: ' if order_items_created else 'Order Already Exists: '
                self.stdout.write(self.style.SUCCESS(f"{order_items_status} - {row['order_item_id']} - {row['unit_price']} -> {imported_rows}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error: {e}"))
        self.stdout.write(self.style.SUCCESS(f"Done: {imported_rows} found..."))