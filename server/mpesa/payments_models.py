from django.db import models
from .models import Order  # your existing Order model


class MpesaTransaction(models.Model):
    """One row per STK Push attempt. An order can have more than one row here
    if the customer's first attempt fails and they retry."""

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("success", "Success"),
        ("failed", "Failed"),
        ("cancelled", "Cancelled by user"),
    ]

    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="mpesa_transactions")
    phone_number = models.CharField(max_length=15)  # format: 2547XXXXXXXX
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    # IDs Safaricom gives us immediately when we initiate the push
    merchant_request_id = models.CharField(max_length=100, blank=True)
    checkout_request_id = models.CharField(max_length=100, blank=True, db_index=True)

    # Filled in later, once the callback arrives
    mpesa_receipt_number = models.CharField(max_length=50, blank=True)
    result_code = models.CharField(max_length=10, blank=True)
    result_desc = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.order.order_id} — {self.status} ({self.phone_number})"
