from django.shortcuts import render
from .serializers import FinancialSerializer
from .models import Financial
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView

# Create your views here.
class FinancialListView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = Financial.objects.all()
    serializer_class = FinancialSerializer

    search_fields = []
    ordering_fields = []
    filterset_fields = []

class FinancialDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [AllowAny]
    queryset = Financial.objects.all()
    serializer_class = FinancialSerializer