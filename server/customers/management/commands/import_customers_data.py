from django.core.management.base import BaseCommand
from customers.models import Customer
from django.contrib.auth import get_user_model
import pandas as pd
import os

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        file = 'data/customers.csv'

        if os.path.exists(file):
            self.stdout.write(self.style.SUCCESS(f"{len(file)} rows found..."))

        try:
            df = pd.read_csv(file)
            User = get_user_model()
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error: {e}"))
            return

        imported_rows = 0
        for _, row in df.iterrows():
            try:

                user, user_created = User.objects.get_or_create(
                    email=row['email'],
                )
                user_status = 'User Created: ' if user_created else 'User Already Exists: '
                self.stdout.write(self.style.SUCCESS(f"{user_status} - {row['email']}"))

                customer, customer_created = Customer.objects.get_or_create(
                    customer_id=row['customer_id'],
                    user = user,
                    defaults={
                        'first_name':row['first_name'],
                        'last_name':row['last_name'],
                        'email':row['email'],
                        'phone':row['phone'],
                        'address':row['address'],
                        'city':row['city'],
                        'country':row['country'],
                        'signup_date':row['signup_date'],
                    }
                )
                customer_status = 'Customer Created: ' if customer_created else 'Customer Already Exists: '
                self.stdout.write(self.style.SUCCESS(f'{customer_status} - {row['customer_id']} - {user} - {row['email']} - {imported_rows}'))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error: {e}"))
        self.stdout.write(self.style.SUCCESS(f"Done: {imported_rows} found..."))

