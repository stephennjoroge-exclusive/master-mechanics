from django.shortcuts import render
from .serializers import OrderSerializer, Order_itemsSerializer
from .models import Order, Order_items
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView

# Create your views here.
class OrderListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    search_fields = []
    ordering_fields = []
    filterset_fields = []

class OrderDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [AllowAny]
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class Order_itemsListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Order_items.objects.all()
    serializer_class = Order_itemsSerializer

    search_fields = []
    ordering_fields = []
    filterset_fields = []

class Order_itemsDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [AllowAny]
    queryset = Order_items.objects.all()
    serializer_class = Order_itemsSerializer