from django.contrib import admin
from .models import Financial

# Register your models here.
class FinancialAdmin(admin.ModelAdmin):
    list_display = ['financial_id', 'order', 'customer', 'order_date', 'revenue', 'shipping_fee', 'total',
                    'cost_of_goods_sold', 'gross_margin_percent' ]
    ordering = ['order_date']
    list_filter = ['status']
    list_per_page = 10

admin.site.register(Financial, FinancialAdmin)
