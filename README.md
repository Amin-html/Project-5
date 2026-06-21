# 🎬 CinemaHub

Онлайн кинотеатр — Проект 5 из 10.

## Стек
- Python 3.13 + Django 5.2
- PostgreSQL + Docker

## Функционал
- 🎬 Каталог фильмов и сериалов
- 🏷️ Фильтр по жанрам и типу контента
- 🔍 Поиск по названию
- 👑 Подписка — 1/3/12 месяцев
- 🔒 Premium контент только для подписчиков
- ⭐ Отзывы и рейтинг 1-10
- 📺 Эпизоды сериалов по сезонам

## Запуск
```bash
git clone https://github.com/Amin-html/Project-5.git
cd Project-5
docker-compose up --build
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
```