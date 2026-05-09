from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Cart
from store.models import Product
from .models import Order

@login_required
def add_to_cart(request, product_id):
    product = Product.objects.get(id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('home')


@login_required
def view_cart(request):
    cart_items = Cart.objects.filter(user=request.user)

    total = 0
    for item in cart_items:
        total += item.product.price * item.quantity

    return render(request,'cart.html',{'cart_items':cart_items,'total':total})


@login_required
def remove_cart(request, cart_id):
    Cart.objects.get(id=cart_id).delete()
    return redirect('view_cart')


@login_required
def place_order(request):
    cart_items = Cart.objects.filter(user=request.user)

    for item in cart_items:
        Order.objects.create(
            user=request.user,
            product=item.product,
            quantity=item.quantity,
            total_price=item.product.price * item.quantity
        )

    cart_items.delete()  # clear cart
    return render(request,'order_success.html')
