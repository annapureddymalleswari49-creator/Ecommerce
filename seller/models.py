from django.db import models
from accounts.models import User


class Seller(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    shop_name = models.CharField(max_length=100)
    verified = models.BooleanField(default=True)

class SellerOTP(models.Model):
    email = models.EmailField()
    otp = models.CharField(max_length=6)



    
    def __str__(self):
        return self.shop_name
