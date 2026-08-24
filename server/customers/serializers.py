from rest_framework import serializers
from .models import Customer

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['customer_id', 'user', 'first_name', 'last_name', 'email', 'phone',
                  'address', 'city', 'country', 'signup_date']