from django.db import models

class Genre(models.Model):
    name = models.CharField(max_length=100) # название жанра — Боевик, Комедия
    slug = models.SlugField(unique=True)   # URL-friendly версия — action, comedy

    def __str__(self):
        return self.name

class Movie(models.Model):
    # Тип контента — фильм или сериал
    TYPE_CHOICES = [
        ('movie', 'Фильм'),
        ('series', 'Сериал')
    ]
    # ForeignKey — связь многие к одному
    # Один жанр может быть у многих фильмов
    # on_delete=CASCADE — при удалении жанра удаляются все его фильмы
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)    # название фильма
    description = models.TextField()   # описание
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='movie')
    year = models.IntegerField()    # год выхода
    director = models.CharField(max_length=100)   # режиссёр
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)   # сохраняется в media/posters/
    # Ссылка на YouTube трейлер
    # blank=True — необязательное поле
    trailer = models.URLField(blank=True) # YouTube ссылка
    # Контент только для подписчиков
    # default=False — обычно фильмы бесплатные
    is_premium = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Episode(models.Model): # для сериалов
    # Эпизоды только для сериалов
    # related_name — позволяет обращаться movie.episodes.all()
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    season = models.IntegerField()  # номер сезона
    episode = models.IntegerField()  # номер эпизода
    title = models.CharField(max_length=200)  # название эпизода
    duration = models.IntegerField()   # длительность в минутах

    class Meta:
        # Сортировка по умолчанию — по сезону и эпизоду
        ordering = ['season', 'episode']

    def __str__(self):
        return f'{self.movie} S{self.season} E{self.episode}'

# Create your models here.
