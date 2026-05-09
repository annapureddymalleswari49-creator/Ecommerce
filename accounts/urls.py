from django.urls import path
from django.contrib.auth import views as auth_views
from django import forms
from django.contrib.auth.forms import SetPasswordForm
from . import views

class CustomSetPasswordForm(SetPasswordForm):
    new_password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class':'form-control'})
    )
    new_password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class':'form-control'})
    )

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    path('password_reset/',
         auth_views.PasswordResetView.as_view(template_name='forgot.html'),
         name='password_reset'),

    path('password_reset_done/',
         auth_views.PasswordResetDoneView.as_view(template_name='forgot_done.html'),
         name='password_reset_done'),

    path('reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(
             template_name='reset_confirm.html',
             form_class=CustomSetPasswordForm
         ),
         name='password_reset_confirm'),

    path('reset_done/',
         auth_views.PasswordResetCompleteView.as_view(template_name='reset_complete.html'),
         name='password_reset_complete'),


    path('forgot/', views.forgot_password, name='forgot'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('new-password/', views.new_password, name='new_password'),

]
