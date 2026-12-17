from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class UserData(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='userdata'
        )
    total_expense = models.IntegerField(default=0)

    def __int__(self):
        return self.user.username

class Expense(models.Model):
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="expense"
        )
    amount = models.IntegerField()
    category = models.CharField(max_length=64)
    description = models.CharField(max_length=64)
    date = models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return self.owner

