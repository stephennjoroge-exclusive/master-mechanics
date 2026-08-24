"""
Thin wrapper around Safaricom's Daraja API.
Sandbox base URL: https://sandbox.safaricom.co.ke
Production base URL: https://api.safaricom.co.ke   (only switch once Safaricom approves you)
"""
import base64
import requests
from datetime import datetime
from django.conf import settings


class MpesaClient:
    def __init__(self):
        self.base_url = settings.MPESA_BASE_URL  # sandbox or production
        self.consumer_key = settings.MPESA_CONSUMER_KEY
        self.consumer_secret = settings.MPESA_CONSUMER_SECRET
        self.shortcode = settings.MPESA_SHORTCODE          # your paybill/till number
        self.passkey = settings.MPESA_PASSKEY               # given alongside shortcode by Safaricom
        self.callback_url = settings.MPESA_CALLBACK_URL     # must be a public HTTPS URL

    def get_access_token(self):
        """OAuth token, valid ~1 hour. Fetch fresh before each STK push (simplest,
        avoids needing a token cache for a first version)."""
        url = f"{self.base_url}/oauth/v1/generate?grant_type=client_credentials"
        response = requests.get(url, auth=(self.consumer_key, self.consumer_secret), timeout=15)
        response.raise_for_status()
        return response.json()["access_token"]

    def _password_and_timestamp(self):
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        raw = f"{self.shortcode}{self.passkey}{timestamp}"
        password = base64.b64encode(raw.encode()).decode()
        return password, timestamp

    def stk_push(self, phone_number, amount, account_reference, transaction_desc):
        """
        phone_number: format 2547XXXXXXXX (no leading + or 0)
        amount: integer or whole number — Safaricom sandbox rejects decimals
        account_reference: shows on the customer's phone prompt (e.g. your order_id)
        transaction_desc: short description (e.g. "Master Mechanics order")
        """
        access_token = self.get_access_token()
        password, timestamp = self._password_and_timestamp()

        url = f"{self.base_url}/mpesa/stkpush/v1/processrequest"
        headers = {"Authorization": f"Bearer {access_token}"}
        payload = {
            "BusinessShortCode": self.shortcode,
            "Password": password,
            "Timestamp": timestamp,
            "TransactionType": "CustomerPayBillOnline",  # or CustomerBuyGoodsOnline for a Till number
            "Amount": int(amount),
            "PartyA": phone_number,
            "PartyB": self.shortcode,
            "PhoneNumber": phone_number,
            "CallBackURL": self.callback_url,
            "AccountReference": account_reference,
            "TransactionDesc": transaction_desc,
        }

        response = requests.post(url, json=payload, headers=headers, timeout=15)
        response.raise_for_status()
        return response.json()
        # Successful response includes: MerchantRequestID, CheckoutRequestID, ResponseCode "0"
