# Берём официальный образ Python
FROM python:3.13-slim
# Устанавливаем рабочую папку внутри контейнера
WORKDIR /app
# Сначала копируем только requirements.txt
# Это кэшируется — при изменении кода пакеты не переустанавливаются
COPY requirements.txt .
RUN pip install -r requirements.txt
# Копируем весь код проекта
COPY . .
# Открываем порт 8000
EXPOSE 8000
# Команда запуска сервера
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]