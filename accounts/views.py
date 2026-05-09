from django.shortcuts import render, redirect
from .models import User
from django.contrib.auth import authenticate, login, logout
import random
from django.core.mail import send_mail
from .models import PasswordOTP

# HOME already in main urls

def signup(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()
        return redirect('login')

    return render(request,'signup.html')


def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username,password=password)

        if user:
            login(request,user)

            if user.is_seller:
                return redirect('seller_dashboard')
            else:
                return redirect('home')
        else:
            return render(request,'login.html',{'error':'Invalid login'})

    return render(request,'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')


def forgot_password(request):
    if request.method == "POST":
        email = request.POST['email']

        if not User.objects.filter(email=email).exists():
            return render(request,'forgot.html',{'error':'Email not registered'})

        otp = str(random.randint(1000,9999))

        PasswordOTP.objects.update_or_create(email=email,defaults={'otp':otp})

        send_mail(
            'Password Reset OTP',
            f'Your OTP is {otp}',
            'test@gmail.com',
            [email],
            fail_silently=False,
        )

        request.session['reset_email'] = email
        return redirect('verify_otp')

    return render(request,'forgot.html')


# verify otp
def verify_otp(request):
    if request.method == "POST":
        otp = request.POST['otp']
        email = request.session.get('reset_email')

        if PasswordOTP.objects.filter(email=email,otp=otp).exists():
            return redirect('new_password')
        else:
            return render(request,'verify_otp.html',{'error':'Invalid OTP'})

    return render(request,'verify_otp.html')


# new password set
def new_password(request):
    if request.method == "POST":
        password = request.POST['password']
        email = request.session.get('reset_email')

        user = User.objects.get(email=email)
        user.set_password(password)
        user.save()

        return redirect('login')

    return render(request,'new_password.html')