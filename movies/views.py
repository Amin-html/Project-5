from django.shortcuts import render, get_object_or_404
from .models import Movie, Genre

def movie_list(request):
    # Получаем параметры фильтрации из URL
    # например /movies/?genre=action&type=movie&q=интер
    genre_slug = request.GET.get('genre', '')
    content_type = request.GET.get('type', '')
    query = request.GET.get('q', '')

    # Все жанры для кнопок фильтра
    genres = Genre.objects.all()
    # Начинаем с всех фильмов
    movies = Movie.objects.all()

    # Применяем фильтры если они есть
    if genre_slug:
        # filter() — SQL WHERE genre__slug = genre_slug
        movies = movies.filter(genre__slug=genre_slug)
    if content_type:
        movies = movies.filter(type=content_type)
    if query:
        # icontains — поиск без учёта регистра
        movies = movies.filter(title__icontains=query)

    return render(request, 'movies/movie_list.html', {
        'movies': movies,
        'genres': genres,
        'current_genre': genre_slug,
        'current_type': content_type,
        'query': query,
    })

def movie_detail(request, pk):
    # get_object_or_404 — если фильм не найден показывает 404
    movie = get_object_or_404(Movie, pk=pk)

    # Получаем отзывы к этому фильму
    reviews = movie.review_set.all()

    # Считаем средний рейтинг
    avg_rating = None
    if reviews:
        avg_rating = round(
            sum(r.rating for r in reviews) / len(reviews), 1
        )

    # Проверяем есть ли подписка у пользователя
    has_subscription = False
    if request.user.is_authenticated:
        has_subscription = hasattr(request.user, 'subscription') and \
                          request.user.subscription.is_active

    return render(request, 'movies/movie_detail.html', {
        'movie': movie,
        'reviews': reviews,
        'avg_rating': avg_rating,
        'has_subscription': has_subscription,
    })

# Create your views here.
