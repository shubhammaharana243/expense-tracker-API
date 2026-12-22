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

    exp_id = models.PositiveIntegerField()

    amount = models.IntegerField()
    category = models.CharField(max_length=64)
    description = models.CharField(max_length=64)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['owner', 'exp_id'],
                name='unique_expense_id_per_user'
            )
        ]

    def save(self, *args, **kwargs):
        if self._state.adding and not self.exp_id:
            last = Expense.objects.filter(
                owner=self.owner
            ).order_by('-exp_id').first()

            self.exp_id = last.exp_id + 1 if last else 1

        super().save(*args, **kwargs)

