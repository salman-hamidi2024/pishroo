from django.urls import path
from core import views

urlpatterns = [
    path('', views.main, name="homepage"),
    path('list_products', views.shop_page, name="shop"),
    path('product-details/<slug:slug>', views.product_details, name="product_details"),
]

