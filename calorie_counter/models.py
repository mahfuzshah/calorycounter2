from django.db import models
from django.contrib.auth.models import User
from datetime import date
from django.utils import timezone

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100, default='')
    age = models.IntegerField(default=25)
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='M')
    height = models.FloatField(help_text="Height in cm", default=170.0)
    weight = models.FloatField(help_text="Weight in kg", default=70.0)

    def __str__(self):
        return self.name

    def calculate_bmr(self):
        if self.gender == 'M':
            bmr = 66.47 + (13.75 * self.weight) + (5.003 * self.height) - (6.755 * self.age)
        else:
            bmr = 655.1 + (9.563 * self.weight) + (1.850 * self.height) - (4.676 * self.age)
        return round(bmr, 2)

class CalorieEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    food_item = models.CharField(max_length=100, null=True)
    calories_consumed = models.FloatField()
    date = models.DateField(default=date.today)
    time = models.TimeField(default=timezone.now)

    def __str__(self):
        return f"{self.food_item} - {self.calories_consumed} cal"
