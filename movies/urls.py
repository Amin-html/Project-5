from django.urls import path
from . import views

urlpatterns = [
    # /movies/ → список всех фильмов
    path('', views.movie_list, name='movie_list'),
    # /movies/1/ → детальная страница фильма
    path('<int:pk>/', views.movie_detail, name='movie_detail'),
]