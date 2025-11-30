
from django.urls import path
from . import views

urlpatterns = [
    # start_payment funksiyasi uchun URL: /payment/start/101/
    path('start/<int:order_id>/', views.start_payment, name='start_payment'),

    # payment_success funksiyasi uchun URL: /payment/success/
    path('success/', views.payment_success, name='payment_success'),
]