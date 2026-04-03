from django.contrib import admin
from .models import UserProfile, CalorieEntry

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'age', 'gender', 'height', 'weight')

@admin.register(CalorieEntry)
class CalorieEntryAdmin(admin.ModelAdmin):
    list_display = ('user', 'food_item', 'calories_consumed', 'date', 'time')
    list_filter = ('date', 'user')
