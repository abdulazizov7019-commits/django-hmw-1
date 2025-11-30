from django.shortcuts import render

# Create your views here.



from django.http import HttpResponse

def add_to_cart(request, product_id):
    """Mahsulotni savatga qo'shish."""
    return HttpResponse(f"<h1>Orders App: Mahsulot ID {product_id} savatga qo'shildi.</h1>")

def view_cart(request):
    """Savat tarkibini ko'rish va buyurtma berish."""
    return HttpResponse("<h1>Orders App: Savat</h1><p>Buyurtma berish uchun keyingi qadamga o'ting.</p>")