from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    is_seller = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=True)

class PasswordOTP(models.Model):
    email = models.EmailField()
    otp = models.CharField(max_length=6)