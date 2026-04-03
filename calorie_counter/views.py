from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserProfileForm, CalorieEntryForm, CustomUserCreationForm
from .models import UserProfile, CalorieEntry
from datetime import date

def home(request):
    if request.user.is_authenticated:
        return redirect('calorie_counter:dashboard')
    else:
        return redirect('calorie_counter:login')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful.')
            return redirect('calorie_counter:profile_form')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("calorie_counter:dashboard")
        else:
            messages.error(request, "Invalid credentials.")
            return redirect("calorie_counter:login")
    return render(request, 'calorie_counter/login.html')

@login_required
def profile_form(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('calorie_counter:dashboard')
    else:
        form = UserProfileForm(instance=profile)
    return render(request, 'calorie_counter/profile_form.html', {'form': form})

@login_required
def dashboard(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        bmr = profile.calculate_bmr()
        today = date.today()
        entries_today = CalorieEntry.objects.filter(user=request.user, date=today)
        total_consumed = sum(entry.calories_consumed for entry in entries_today)
        remaining = bmr - total_consumed
        context = {
            'bmr': bmr,
            'total_consumed': total_consumed,
            'remaining': remaining,
            'entries': entries_today,
        }
    except UserProfile.DoesNotExist:
        messages.warning(request, 'Please complete your profile first.')
        return redirect('calorie_counter:profile_form')
    return render(request, 'calorie_counter/dashboard.html', context)

@login_required
def add_calorie_entry(request):
    if request.method == 'POST':
        form = CalorieEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            messages.success(request, 'Calorie entry added.')
            return redirect('calorie_counter:dashboard')
    else:
        form = CalorieEntryForm()
    return render(
        request,
        "calorie_counter/add_entry.html",
        {"form": form, "title": "Add Calorie Entry", 'submit': 'Add',},
    )

@login_required
def update_calorie_entry(request, pk):
    entry = get_object_or_404(CalorieEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        form = CalorieEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            messages.success(request, 'Calorie entry updated.')
            return redirect('calorie_counter:dashboard')
    else:
        form = CalorieEntryForm(instance=entry)
    return render(
        request,
        "calorie_counter/add_entry.html",
        {
            "form": form,
            "title": "Edit Calorie Entry",
            "submit": "Update"
        },
    )

@login_required
def delete_calorie_entry(request, pk):
    entry = get_object_or_404(CalorieEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        entry.delete()
        messages.success(request, 'Calorie entry deleted.')
        return redirect('calorie_counter:dashboard')
    return render(request, 'calorie_counter/delete_entry.html', {'entry': entry})

def logout_view(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('calorie_counter:login')

@login_required
def logout(request):
    logout(request)
    return redirect("calorie_counter:login")
