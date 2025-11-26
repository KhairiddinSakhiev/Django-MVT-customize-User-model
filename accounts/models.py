from django.db import models
from django.contrib.auth.models import AbstractUser
from .managers import CustomUserManager
from random import randint
import time

class CustomUser(AbstractUser):
    username = models.CharField(max_length=100, null=True, blank=True)
    email = models.CharField(max_length=200, unique=True)
    
    objects = CustomUserManager()
    
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []
    

class ConfirmEmailCode(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    code_number = models.CharField(max_length=6, unique=True, default=str(randint(100000, 999999)))
    expired_time = models.CharField(default=str(time.time()+20))
    
