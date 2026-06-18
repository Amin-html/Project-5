from django.contrib import admin
from .models import Genre, Movie, Episode

# Показываем эпизоды прямо на странице фильма
class EpisodeInline(admin.TabularInline):
    model = Episode
    extra = 1 # одно пустое поле для добавления

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    # Колонки в списке фильмов
    list_display = ['title', 'genre', 'type', 'year', 'is_premium']
    # Фильтры справа
    list_filter = ['genre', 'type', 'is_premium']
    # Поиск по названию и режиссёру
    search_fields = ['title', 'director']
    # Эпизоды показываем прямо здесь
    inlines = [EpisodeInline]

admin.site.register(Genre)

# Register your models here.
