from django.contrib import admin
from django.urls import path
from nutrition import views as nutrition_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', nutrition_views.home_dashboard, name='dashboard'),
    path('profile/', nutrition_views.edit_profile, name='edit_profile'),
    path('log/', nutrition_views.add_daily_record, name='add_record'),
]