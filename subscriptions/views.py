from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
from .models import Subscription

@login_required
def subscription_page(request):
    # Проверяем есть ли уже подписка
    try:
        subscription = request.user.subscription
    except Subscription.DoesNotExist:
        subscription = None

    return render(request, 'subscriptions/subscription_page.html', {
        'subscription': subscription
    })

@login_required
def subscription_activate(request):
    if request.method == 'POST':
        # Получаем количество месяцев из формы
        months = int(request.POST.get('months', 1))
        # Считаем дату окончания
        end_date = timezone.now().date() + timedelta(days=30 * months)
        # Создаём или обновляем подписку
        subscription, created = Subscription.objects.get_or_create(
            user=request.user,
            defaults={'end_date': end_date}
        )
        if not created:
            # Если подписка уже есть — продлеваем
            subscription.end_date = end_date
            subscription.is_active = True
            subscription.save()

        return redirect('subscriptions_page')

    return redirect('subscriptions_page')

# Create your views here.
