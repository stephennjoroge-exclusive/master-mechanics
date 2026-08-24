from django.shortcuts import render
from .serializers import ProductSerializer, CategorySerializer, SupplierSerializer, ProductImageSerializer
from .models import Product, Category, Supplier, ProductImage
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView

# Create your views here.
class ProductListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    search_fields = []
    ordering_fields = []
    filterset_fields = []

class ProductDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [AllowAny]
    queryset = Product.objects.all()
    serializer_class = ProductSerializer




class CategoryListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    search_fields = []
    ordering_fields = []
    filterset_fields = []

class CategoryDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [AllowAny]
    queryset = Category.objects.all()
    serializer_class = CategorySerializer



class SupplierListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer

    search_fields = []
    ordering_fields = []
    filterset_fields = []

class SupplierDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [AllowAny]
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer



class ProductImageListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer

    search_fields = []
    ordering_fields = []
    filterset_fields = []

class ProductImageDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [AllowAny]
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer

