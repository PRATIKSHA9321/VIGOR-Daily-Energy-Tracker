import datetime
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from health.models import UserProfile, DailyLog
from nutrition.forms import DailyLogForm, UserProfileForm

def calculate_energy_metrics(log, profile):
    """Calculates user wellness metrics based on profile goals."""
    score = 100
    shortfalls = []
    suggestions = []
    
    if log.water_intake_ml < profile.water_goal_ml:
        shortfalls.append(f"Dehydration (Short by {profile.water_goal_ml - log.water_intake_ml}ml)")
        score -= 30
        suggestions.append("Cucumber salad or mineral water")
        
    if log.sleep_hours < profile.sleep_goal_hours:
        shortfalls.append("Sleep Deprivation")
        score -= 20
        suggestions.append("Magnesium-rich foods (almonds, spinach)")
        
    if log.missed_breakfast or log.missed_lunch or log.missed_dinner:
        shortfalls.append("Irregular Meal Timing")
        score -= 15
        suggestions.append("Balanced protein snacks")
        
    return {'score': max(score, 10), 'shortfalls': shortfalls, 'suggestions': suggestions}

@login_required
def home_dashboard(current_request):
    profile = UserProfile.objects.filter(user=current_request.user).first()
    if not profile:
        return redirect('edit_profile')
    
    today_date = datetime.date.today()
    log = DailyLog.objects.filter(user=current_request.user, date=today_date).first()
    
    # FETCH ENTIRE LOG HISTORY FOR YOUR TEACHER TO SEE
    all_history = DailyLog.objects.filter(user=current_request.user).order_by('-date')
    
    analysis = None
    if log:
        analysis = calculate_energy_metrics(log, profile)

    context = {
        'log': log,
        'analysis': analysis,
        'profile': profile,
        'all_history': all_history
    }
    return render(current_request, 'nutrition/home.html', context)

@login_required
def edit_profile(current_request):
    profile, _ = UserProfile.objects.get_or_create(
        user=current_request.user, 
        defaults={'age': 25, 'gender': 'M', 'weight_kg': 60, 'height_cm': 170}
    )
    if current_request.method == 'POST':
        form = UserProfileForm(current_request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = UserProfileForm(instance=profile)
    return render(current_request, 'nutrition/edit_profile.html', {'form': form})

@login_required
def add_daily_record(current_request):
    today_date = datetime.date.today()
    log = DailyLog.objects.filter(user=current_request.user, date=today_date).first()
    
    if current_request.method == 'POST':
        form = DailyLogForm(current_request.POST, instance=log)
        if form.is_valid():
            new_log = form.save(commit=False)
            new_log.user = current_request.user
            new_log.date = today_date
            new_log.save()
            return redirect('dashboard')
    else:
        form = DailyLogForm(instance=log)
    return render(current_request, 'nutrition/addrecord.html', {'form': form, 'today': today_date})