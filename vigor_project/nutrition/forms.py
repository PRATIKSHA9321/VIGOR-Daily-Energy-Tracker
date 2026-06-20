from django import forms
from health.models import DailyLog, UserProfile

class DailyLogForm(forms.ModelForm):
    class Meta:
        model = DailyLog
        fields = [
            'today_goal',
            'water_intake_ml', 
            'sleep_hours', 
            'working_hours', 
            'exercise_time_minutes', 
            'missed_breakfast', 
            'missed_lunch', 
            'missed_dinner'
        ]
        widgets = {
            'today_goal': forms.Select(attrs={'class': 'form-select'}),
            'water_intake_ml': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 2500'}),
            'sleep_hours': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5', 'placeholder': 'e.g. 7.5'}),
            'working_hours': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5', 'placeholder': 'e.g. 8.0'}),
            'exercise_time_minutes': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 45'}),
            'missed_breakfast': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'missed_lunch': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'missed_dinner': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['age', 'gender', 'weight_kg', 'height_cm']
        widgets = {
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 25'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'weight_kg': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 70'}),
            'height_cm': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 175'}),
        }