from django.urls import path
from . import views

urlpatterns = [
    path('categories/', views.category_list, name='category-list'),
    path('masters/', views.master_list, name='master-list'),
    path('orders/', views.order_list, name='order-list'),
]