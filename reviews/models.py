from django.db import models
from movies.models import Movie
from django.contrib.auth.models import User

class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    # Оценка от 1 до 10
    rating = models.IntegerField()   # 1-10
    text = models.TextField()
    # auto_now_add=True — дата ставится автоматически при создании
    created_at = models.DateTimeField(auto_created=True)

    class Meta:
        # Уникальная пара — один пользователь не может оставить
        # два отзыва на один фильм
        unique_together = ['user', 'movie']  # один отзыв на фильм
        # Сортировка — новые отзывы сначала
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user} - {self.movie} - {self.rating}/10'

# Create your models here.
