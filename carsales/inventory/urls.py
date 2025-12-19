from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.CarListView.as_view(), name='car_list'),
    path('cars/<slug:slug>/', views.CarDetailView.as_view(), name='car_detail'),
]
