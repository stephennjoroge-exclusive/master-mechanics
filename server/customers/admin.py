from django.contrib import admin
from .models import Customer

# Register your models here.
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['customer_id', 'user', 'first_name', 'last_name', 'email', 'phone',
                     'address', 'city']
    ordering = ['signup_date']
    list_per_page = 10

admin.site.register(Customer, CustomerAdmin)