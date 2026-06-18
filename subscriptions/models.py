from django.db import models
from django.contrib.auth.models import User

class Subscription(models.Model):
    # OneToOneField — один пользователь = одна подписка
    # В отличие от ForeignKey нельзя иметь две подписки
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    start_date = models.DateTimeField(auto_now_add=True)    # дата начала — ставится автоматически
    end_date = models.DateTimeField()   # дата окончания
    is_active = models.BooleanField(default=True)   # активна ли подписка

    def __str__(self):
        return f'{self.user} - до {self.end_date}'


# Create your models here.
