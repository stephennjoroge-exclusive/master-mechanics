from django.urls import path
from . import views

urlpatterns = [
    path('', views.FinancialListView.as_view()),
    path('<int:pk>/', views.FinancialDetailView.as_view())
]