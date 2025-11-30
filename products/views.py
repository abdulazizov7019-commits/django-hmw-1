from django.shortcuts import render

# Create your views here.



from django.http import HttpResponse

def product_list(request):
    """Barcha mahsulotlar ro'yxatini ko'rsatish."""
    return HttpResponse("<h1>Products App: Mahsulotlar katalogi</h1><p>Barcha e'londagi mahsulotlar shu yerda.</p>")

def product_detail(request, product_id):
    """Alohida mahsulot haqida batafsil ma'lumot funksiyasi."""
    return HttpResponse(f"<h1>Products App: Mahsulot ID: {product_id}</h1><p>Tanlangan mahsulotning narxi va tavsifi.</p>")