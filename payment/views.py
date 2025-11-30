from django.shortcuts import render

# Create your views here.



from django.http import HttpResponse

def start_payment(request, order_id):
    """To'lov jarayonini boshlash."""
    return HttpResponse(f"<h1>Payment App: Buyurtma {order_id} uchun to'lov boshlandi.</h1>")

def payment_success(request):
    """To'lov muvaffaqiyatli yakunlangani haqida xabar."""
    return HttpResponse("<h1>Payment App: To'lov muvaffaqiyatli yakunlandi!</h1><p>Buyurtmangiz yo'lga qo'yildi.</p>")