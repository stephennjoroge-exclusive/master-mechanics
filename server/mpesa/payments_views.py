import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404

from .models import Order
from .payments_models import MpesaTransaction
from .mpesa_client import MpesaClient


@require_POST
def initiate_payment(request, order_id):
    """
    Frontend calls this when the customer clicks "Pay with M-Pesa" at checkout
    and has entered their phone number.
    Expects POST body: { "phone_number": "2547XXXXXXXX" }
    """
    order = get_object_or_404(Order, order_id=order_id)
    body = json.loads(request.body)
    phone_number = body.get("phone_number")

    if not phone_number or not phone_number.startswith("254"):
        return JsonResponse({"error": "Phone number must be in format 2547XXXXXXXX"}, status=400)

    client = MpesaClient()
    try:
        result = client.stk_push(
            phone_number=phone_number,
            amount=order.total,
            account_reference=order.order_id,
            transaction_desc=f"Master Mechanics order {order.order_id}",
        )
    except Exception as e:
        return JsonResponse({"error": f"Failed to reach M-Pesa: {str(e)}"}, status=502)

    if result.get("ResponseCode") != "0":
        return JsonResponse({"error": result.get("errorMessage", "Push rejected")}, status=400)

    # Save a pending record — we'll update it once the callback arrives below
    MpesaTransaction.objects.create(
        order=order,
        phone_number=phone_number,
        amount=order.total,
        merchant_request_id=result["MerchantRequestID"],
        checkout_request_id=result["CheckoutRequestID"],
        status="pending",
    )

    return JsonResponse({
        "message": "Check your phone to enter your M-Pesa PIN.",
        "checkout_request_id": result["CheckoutRequestID"],
    })


@csrf_exempt  # Safaricom's servers can't send a Django CSRF token
@require_POST
def mpesa_callback(request):
    """
    This is the CallBackURL you register with Safaricom. It must be a public
    HTTPS URL — use ngrok while developing locally, since Safaricom's servers
    can't reach localhost.
    """
    data = json.loads(request.body)
    stk_callback = data["Body"]["stkCallback"]

    checkout_request_id = stk_callback["CheckoutRequestID"]
    result_code = stk_callback["ResultCode"]
    result_desc = stk_callback["ResultDesc"]

    try:
        transaction = MpesaTransaction.objects.get(checkout_request_id=checkout_request_id)
    except MpesaTransaction.DoesNotExist:
        # Acknowledge anyway — Safaricom will retry if we return an error status
        return JsonResponse({"ResultCode": 0, "ResultDesc": "Accepted"})

    transaction.result_code = str(result_code)
    transaction.result_desc = result_desc

    if result_code == 0:
        # Payment succeeded — pull the receipt number out of the metadata list
        metadata = {item["Name"]: item.get("Value") for item in stk_callback["CallbackMetadata"]["Item"]}
        transaction.mpesa_receipt_number = metadata.get("MpesaReceiptNumber", "")
        transaction.status = "success"

        # Mark the actual order as paid
        transaction.order.status = "processing"
        transaction.order.save()
    else:
        # 1032 = user cancelled on their phone, anything else = generic failure
        transaction.status = "cancelled" if result_code == 1032 else "failed"

    transaction.save()

    # Safaricom just needs a 200 response with this exact shape — it does not
    # care what you actually send back to the customer's browser.
    return JsonResponse({"ResultCode": 0, "ResultDesc": "Accepted"})
