from django.urls import path
from . import payments_views as views

urlpatterns = [
    path("orders/<str:order_id>/pay/", views.initiate_payment, name="mpesa-initiate"),
    path("mpesa/callback/", views.mpesa_callback, name="mpesa-callback"),
]
