from django.db import models
from django.conf import settings
# Create your models here.
class Customer(models.Model):
    customer_id = models.CharField(max_length=100, primary_key=True, unique=True)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    signup_date = models.DateField()

    def __str__(self):
        return f"{self.customer_id} {self.first_name} {self.last_name}"

