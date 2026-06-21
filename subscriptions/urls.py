from django.urls import path
from . import views

urlpatterns = [
    # Страница оформления подписки
    path('', views.subscription_page, name='subscriptions_page'),
    # Активация подписки после оплаты
    path('activate/', views.subscription_activate, name='subscriptions_activate'),
]