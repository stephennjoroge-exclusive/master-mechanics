# Add to your Django settings.py
# Load these from environment variables (.env file) — NEVER hardcode or commit
# real credentials to git. Use python-decouple or django-environ to read them.

import os

MPESA_ENV = os.environ.get("MPESA_ENV", "sandbox")  # "sandbox" or "production"

MPESA_BASE_URL = (
    "https://sandbox.safaricom.co.ke" if MPESA_ENV == "sandbox"
    else "https://api.safaricom.co.ke"
)

MPESA_CONSUMER_KEY = os.environ.get("MPESA_CONSUMER_KEY")
MPESA_CONSUMER_SECRET = os.environ.get("MPESA_CONSUMER_SECRET")
MPESA_SHORTCODE = os.environ.get("MPESA_SHORTCODE")       # e.g. 174379 for sandbox testing
MPESA_PASSKEY = os.environ.get("MPESA_PASSKEY")
MPESA_CALLBACK_URL = os.environ.get("MPESA_CALLBACK_URL")  # e.g. https://your-ngrok-url.ngrok.io/api/mpesa/callback/
