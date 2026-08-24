from rest_framework import serializers
from .models import Financial

class FinancialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Financial
        fields = ['financial_id', 'order', 'customer', 'order_date',  'status', 'revenue', 'tax', 'shipping_fee',
                  'total', 'cost_of_goods_sold', 'gross_profit', 'gross_margin_percent']