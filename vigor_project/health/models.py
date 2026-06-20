from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class UserProfile(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    age = models.IntegerField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    weight_kg = models.FloatField()
    height_cm = models.FloatField()
    
    # Target benchmarks
    water_goal_ml = models.IntegerField(default=3000)
    sleep_goal_hours = models.FloatField(default=8.0)

    def __str__(self):
        return f"{self.user.username}'s Profile"

class DailyLog(models.Model):
    GOAL_CHOICES = [
        ('ENERGY', 'Want More Energy'),
        ('CONC', 'Better Concentration'),
        ('MUSCLE', 'Muscle Gain'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='daily_logs')
    date = models.DateField(default=timezone.now)
    
    # Trackers
    water_intake_ml = models.IntegerField(default=0)
    sleep_hours = models.FloatField(default=0.0)
    working_hours = models.FloatField(default=0.0)
    exercise_time_minutes = models.IntegerField(default=0)
    today_goal = models.CharField(max_length=10, choices=GOAL_CHOICES, default='ENERGY')
    
    # Flags for skipped meals
    missed_breakfast = models.BooleanField(default=False)
    missed_lunch = models.BooleanField(default=False)
    missed_dinner = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ('user', 'date')

    def __str__(self):
        return f"{self.user.username} - {self.date}"