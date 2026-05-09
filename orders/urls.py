from django.urls import path
from . import views

urlpatterns = [
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),
    path('remove/<int:cart_id>/', views.remove_cart, name='remove_cart'),
    path('place-order/', views.place_order, name='place_order'),
]
