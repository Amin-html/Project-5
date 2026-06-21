from django.urls import path
from . import views

urlpatterns = [
    # Добавить отзыв к фильму
    path('add/<int:movie_pk>/', views.review_add, name='review_add'),
]