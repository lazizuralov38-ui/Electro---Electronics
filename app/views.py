from django.shortcuts import render

def home_page(request):
    return render(request, 'index.html')

def shop_page(request):
    return render(request, 'shop.html')

def single_page(request):
    return render(request, 'single.html')

def cart_page(request):
    return render(request, 'cart.html')

def checkout_page(request):
    return render(request, 'checkout.html')

def contact_page(request):
    return render(request, 'contact.html')

def bestseller_page(request):
    return render(request, 'bestseller.html')
