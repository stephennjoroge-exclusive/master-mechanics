from django.urls import path
from . import views

urlpatterns = [
    path('', views.CartListView.as_view()),
    path('<int:pk>/', views.CartDetailView.as_view())
]