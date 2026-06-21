from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Review
from movies.models import Movie

@login_required
def review_add(request, movie_pk):
    movie = get_object_or_404(Movie, pk=movie_pk)
    # Проверяем не оставлял ли уже отзыв
    existing = Review.objects.filter(
        user=request.user,
        movie=movie
    ).first()
    if request.method == 'POST':
        rating = request.POST.get('rating', 5)
        text = request.POST.get('text', '')
        if existing:
            # Обновляем существующий отзыв
            existing.rating = rating
            existing.text = text
            existing.save()
        else:
            # Создаём новый отзыв
            Review.objects.create(
                user=request.user,
                movie=movie,
                rating=rating,
                text=text
            )
        return redirect('movie_detail', pk=movie_pk)
    return render(request, 'reviews/reviews_add.html', {
        'movie': movie,
        'existing': existing,
    })

# Create your views here.
