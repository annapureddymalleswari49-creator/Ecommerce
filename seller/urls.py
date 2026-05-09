from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.seller_register, name='seller_register'),
    path('dashboard/', views.seller_dashboard, name='seller_dashboard'),
    path('login/', views.seller_login, name='seller_login'),
    path('verify/', views.seller_verify, name='seller_verify'),
    path('add-product/', views.add_product, name='add_product'),
]
