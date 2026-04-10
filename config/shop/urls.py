from django.urls import path
from shop.views import catalog
from . import views

urlpatterns = [
    path('', views.catalog, name='catalog'),
    path('orders/', views.orders, name='orders'),
    path('create_orders/', views.order_create, name='create_orders')
]