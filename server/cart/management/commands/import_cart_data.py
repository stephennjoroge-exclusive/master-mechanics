from django.core.management.base import BaseCommand
from orders.models import Order
from customers.models import Customer
from products.models import Product
from cart.models import Cart, Cart_items
import pandas as pd
import os

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        cart_file = 'data/carts.csv'
        cart_items_file = 'data/cart_items.csv'

        if os.path.exists(cart_file):
            self.stdout.write(self.style.SUCCESS(f"{len(cart_file)} rows found..."))

        if os.path.exists(cart_items_file):
            self.stdout.write(self.style.SUCCESS(f"{len(cart_items_file)} rows found..."))

        try:
            cart_df = pd.read_csv(cart_file)
            cart_items_df = pd.read_csv(cart_items_file)
            df = cart_df.merge(cart_items_df, on='cart_id')

            df['created_at'] = pd.to_datetime(df['created_at'], errors='coerce')
            df['updated_at'] = pd.to_datetime(df['updated_at'], errors='coerce')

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

                order = None
                converted_order_id = row.get('converted_order_id')

                if pd.notna(converted_order_id):
                    try:
                        order = Order.objects.get(order_id=row['converted_order_id'])
                        if pd.isna(order):
                            continue
                    except Order.DoesNotExist:
                        self.stdout.write(self.style.ERROR(f"Order does not exist: {row['converted_order_id']}"))
                        continue

                cart, cart_created = Cart.objects.get_or_create(
                    cart_id=row['cart_id'],
                    defaults={
                        'customer': customer,
                        'status':row['status'],
                        'created_at':row['created_at'],
                        'updated_at':row['updated_at'],
                        'converted_order_id' : order,
                    }
                )
                cart_status = 'Cart Created: ' if cart_created else 'Cart Already Exists: '
                self.stdout.write(self.style.SUCCESS(f'{cart_status} - {row['created_at']} - {customer} - {row['cart_id']}'))

                try:
                    product = Product.objects.get(product_id=row['product_id'])
                except Product.DoesNotExist:
                    self.stdout.write(self.style.ERROR(f"Product does not exist: {row['product_id']}"))
                    continue
                
                cart_items, cart_items_created = Cart_items.objects.get_or_create(
                    cart_item_id = row['cart_item_id'],
                    defaults={
                        'cart': cart,
                        'product': product,
                        'quantity': row['quantity'],
                        'unit_price_snapshot': row['unit_price_snapshot'],
                        'added_at': row['added_at'],
                    }
                )
                imported_rows += 1
                cart_items_status = 'Cart Items Created: ' if cart_items_created else 'Cart Already Exists: '
                self.stdout.write(self.style.SUCCESS(f"{cart_items_status} - {row['cart_item_id']} - {row['unit_price_snapshot']} -> {imported_rows}"))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error: {e}"))
        self.stdout.write(self.style.SUCCESS(f"Done: {imported_rows} found..."))