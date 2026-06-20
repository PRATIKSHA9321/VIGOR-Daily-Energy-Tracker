from django.contrib import admin
from .models import UserProfile, DailyLog

# Register your database models here so they show up in the Admin Panel
admin.site.register(UserProfile)
admin.site.register(DailyLog)