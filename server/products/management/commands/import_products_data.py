from django.core.management.base import BaseCommand
from products.models import Product, Category, Supplier, ProductImage
import pandas as pd
import os

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        product_file = 'data/products.csv'
        category_file = 'data/categories.csv'
        supplier_file = 'data/suppliers.csv'
        product_image_file = 'data/product_images.csv'

        if os.path.exists(product_file):
            self.stdout.write(self.style.SUCCESS(f"{len(product_file)} products rows found..."))

        if os.path.exists(category_file):
            self.stdout.write(self.style.SUCCESS(f"{len(category_file)} products rows found..."))

        if os.path.exists(supplier_file):
            self.stdout.write(self.style.SUCCESS(f"{len(supplier_file)} products rows found..."))

        if os.path.exists(product_image_file):
            self.stdout.write(self.style.SUCCESS(f"{len(product_image_file)} products rows found..."))

        try:
            product_df = pd.read_csv(product_file)
            category_df = pd.read_csv(category_file)
            supplier_df = pd.read_csv(supplier_file)
            product_image_df = pd.read_csv(product_image_file)
            df = product_df.merge(product_image_df, on='product_id')

            print(df)

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error: {e}"))

        category_imported_rows = 0
        for _, row in category_df.iterrows():
            try:
                category, created = Category.objects.get_or_create(
                    category_id = row['category_id'],
                    defaults = {
                        'category_name': row['category_name'],
                        'description': row['description']
                    }
                )
                category_imported_rows += 1
                status = 'Category Created: ' if created else 'Category Already Existed: '
                self.stdout.write(self.style.SUCCESS(f"{status} - {row['category_id']} - {row['category_name']} - {category_imported_rows}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error: {e}"))
        self.stdout.write(self.style.SUCCESS(f"Done: {category_imported_rows} found..."))


        imported_supplier_rows = 0
        for _, row in supplier_df.iterrows():
            try:
                supplier, supplier_created = Supplier.objects.get_or_create(
                    supplier_id = row['supplier_id'],
                    contact_name = row['contact_name'],
                    email = row['email'],
                    phone = row['phone'],
                    city = row['city'],
                    country = row['country'],
                )
                imported_supplier_rows += 1
                supplier_status = 'Supplier Created' if supplier_created else 'Supplier Already Exists: '
                self.stdout.write(self.style.SUCCESS(f'{supplier_status} - {row['supplier_name']} - {row['contact_name']} - {row['email']} - {imported_supplier_rows}'))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error: {e}"))
        self.stdout.write(self.style.SUCCESS(f"Done: {imported_supplier_rows} rows found..."))


        imported_product_rows = 0
        for _, row in df.iterrows():
            try:
                try:
                    supplier = Supplier.objects.get(supplier_id=row['supplier_id'])
                except Supplier.DoesNotExist:
                    self.stdout.write(self.style.ERROR(f"Supplier does not exist: {row['supplier_id']}"))
                    continue

                product, product_created = Product.objects.get_or_create(
                    product_id=row['product_id'],
                    defaults={
                        'sku': row['sku'],
                        'product_name': row['product_name'],
                        'category': category,
                        'supplier': supplier,
                        'brand': row['brand'],
                        'price': row['price'],
                        'cost_price': row['cost_price'],
                        'stock_quantity': row['stock_quantity'],
                        'reorder_level': row['reorder_level'],
                        'weight_kg': row['weight_kg'],
                        'description': row['description'],
                        'is_active': row['is_active'],
                    }
                )
                product_status = 'Product Created: ' if product_created else 'Product Already Exists: '
                self.stdout.write(self.style.SUCCESS(f"{product_status} - {row['product_id']} - {category} - {row['product_name']}"))

                product_image, product_image_created = ProductImage.objects.get_or_create(
                    image_id=row['image_id'],
                    defaults={
                        'product' : product,
                        'image_path' : row['image_path_y'],
                        'sort_order' : int(row['sort_order']),
                        'is_primary' : row['is_primary'],
                        'source_split' : row['source_split']
                    }
                )
                imported_product_rows += 1
                product_image_status = 'Product Image Created: ' if product_image_created else 'Product Image Already Exists: '
                self.stdout.write(self.style.SUCCESS(f"{product_image_status} - {row['image_id']} - {product} - {imported_product_rows}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error: {e}"))
        self.stdout.write(self.style.SUCCESS(f"Done: {imported_product_rows} rows found..."))