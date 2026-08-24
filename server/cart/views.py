from django.shortcuts import render
from .serializers import CartSerializer, Cart_itemsSerializer
from .models import Cart, Cart_items
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView

# Create your views here.
class CartListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Cart.objects.all()
    serializer_class = CartSerializer

    search_fields = []
    ordering_fields = []
    filterset_fields = []

class CartDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [AllowAny]
    queryset = Cart.objects.all()
    serializer_class = CartSerializer

class Cart_itemsListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Cart_items.objects.all()
    serializer_class = Cart_itemsSerializer

    search_fields = []
    ordering_fields = []
    filterset_fields = []

class Cart_itemsDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [AllowAny]
    queryset = Cart_items.objects.all()
    serializer_class = Cart_itemsSerializer