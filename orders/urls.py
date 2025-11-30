
from django.urls import path
from . import views

urlpatterns = [
    # add_to_cart funksiyasi uchun URL: /orders/add/5/
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),

    # view_cart funksiyasi uchun URL: /orders/cart/
    path('cart/', views.view_cart, name='view_cart'),
]