

from django.urls import path
from . import views

urlpatterns = [
    # product_list funksiyasi uchun URL: /products/list/
    path('list/', views.product_list, name='product_list'),

    # product_detail funksiyasi uchun URL: /products/12/
    path('<int:product_id>/', views.product_detail, name='product_detail'),
]