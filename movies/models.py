from django.db import models

class Genre(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name

class Movie(models.Model):
    TYPE_CHOICES = [
        ('movie', 'Фильм'),
        ('series', 'Сериал')
    ]
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='movie')
    year = models.IntegerField()
    director = models.CharField(max_length=100)
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)
    trailer = models.URLField(blank=True) # YouTube ссылка
    is_premium = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Episode(models.Model): # для сериалов
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    season = models.IntegerField()
    episode = models.IntegerField()
    title = models.CharField(max_length=200)
    duration = models.IntegerField()   # минуты

    def __str__(self):
        return f'{self.movie} S{self.season} E{self.episode}'

# Create your models here.
