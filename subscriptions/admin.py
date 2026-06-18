from django.contrib import admin
from .models import Subscription

# admin.site.register(Subscription)
@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['user', 'start_date', 'end_date', 'is_active']
    list_filter = ['is_active']




# Register your models here.
