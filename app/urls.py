from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home'),                      # Bosh sahifa (index.html)
    path('shop/', views.shop_page, name='shop'),                # Do'kon
    path('single/', views.single_page, name='single'),          # Mahsulot sahifasi
    path('cart/', views.cart_page, name='cart'),                # Savatcha
    path('checkout/', views.checkout_page, name='checkout'),    # To'lov
    path('contact/', views.contact_page, name='contact'),        # Kontakt
    path('bestseller/', views.bestseller_page, name='bestseller'), 
]