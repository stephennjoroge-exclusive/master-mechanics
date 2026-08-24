from django.core.management.base import BaseCommand
from financials.models import Financial
from customers.models import Customer
from orders.models import Order
import pandas as pd
import os

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        file = 'data/financials.csv'

        if os.path.exists(file):
            self.stdout.write(self.style.SUCCESS(f"{len(file)} rows found..."))

        try:
            df = pd.read_csv(file)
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
                
                try:
                    order = Order.objects.get(order_id=row['order_id'])
                except Order.DoesNotExist:
                    self.stdout.write(self.style.ERROR(f"Order does not exist: {row['order_id']}"))
                    continue

                financial, created = Financial.objects.get_or_create(
                    financial_id=row['financial_id'],
                    defaults={
                        'order': order,
                        'customer': customer,
                        'order_date':row['order_date'],
                        'status':row['status'],
                        'revenue':row['revenue'],
                        'tax':row['tax'],
                        'shipping_fee':row['shipping_fee'],
                        'total':row['total'],
                        'cost_of_goods_sold':row['cogs'],
                        'gross_profit':row['gross_profit'],
                        'gross_margin_percent':row['gross_margin_pct'],
                    }
                )
                status = 'Created: ' if created else 'Already Exists: '
                self.stdout.write(self.style.SUCCESS(f'{status} - {row['revenue']} - {order} - {customer} - {row['financial_id']} - {imported_rows}'))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error: {e}"))
        self.stdout.write(self.style.SUCCESS(f"Done: {imported_rows} found..."))

