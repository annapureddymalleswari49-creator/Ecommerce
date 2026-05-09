from django.shortcuts import render, redirect
from accounts.models import User
from .models import Seller
from store.models import Product
from django.contrib.auth.decorators import login_required
import random
from django.core.mail import send_mail
from django.contrib.auth import login
from accounts.models import User
from .models import SellerOTP
from django.contrib.auth.decorators import login_required


def seller_register(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        shop = request.POST['shop']

        # check username exists
        if User.objects.filter(username=username).exists():
            return render(request,'seller_register.html',
                          {'error':'Username already exists'})

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.is_seller = True
        user.save()

        Seller.objects.create(user=user, shop_name=shop)

        return redirect('login')

    return render(request,'seller_register.html')


@login_required
def seller_dashboard(request):
    if not request.user.is_seller:
        return redirect('home')

    seller = Seller.objects.get(user=request.user)
    products = Product.objects.filter(seller=seller)

    return render(request,'seller_dashboard.html',{'products':products})

# seller otp login
def seller_login(request):
    if request.method == "POST":
        email = request.POST['email']

        if not User.objects.filter(email=email, is_seller=True).exists():
            return render(request,'seller_login.html',{'error':'Not a seller email'})

        otp = str(random.randint(1000,9999))
        SellerOTP.objects.update_or_create(email=email,defaults={'otp':otp})

        send_mail(
            'Seller Login OTP',
            f'Your OTP is {otp}',
            'test@gmail.com',
            [email],
            fail_silently=False,
        )

        request.session['seller_email'] = email
        return redirect('seller_verify')

    return render(request,'seller_login.html')


def seller_verify(request):
    if request.method == "POST":
        otp = request.POST['otp']
        email = request.session.get('seller_email')

        if SellerOTP.objects.filter(email=email,otp=otp).exists():
            user = User.objects.get(email=email)
            login(request,user)
            return redirect('seller_dashboard')
        else:
            return render(request,'seller_verify.html',{'error':'Invalid OTP'})

    return render(request,'seller_verify.html')

@login_required
def add_product(request):
    if not request.user.is_seller:
        return redirect('home')

    seller = Seller.objects.get(user=request.user)

    if request.method == "POST":
        name = request.POST['name']
        price = request.POST['price']
        desc = request.POST['desc']
        stock = request.POST['stock']
        image = request.FILES['image']

        Product.objects.create(
            seller=seller,
            name=name,
            price=price,
            description=desc,
            stock=stock,
            image=image
        )
        return redirect('seller_dashboard')

    return render(request,'add_product.html')
