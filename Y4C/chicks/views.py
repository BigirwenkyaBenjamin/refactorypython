from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.urls import reverse
from .forms import UserCreation  # Use relative import if it's in the same app
from .models import *  # Only if you really need all models

def loginpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if hasattr(user, 'is_salesagent') and user.is_salesagent:
                return redirect('/salesagent')
            elif hasattr(user, 'is_manager') and user.is_manager:
                return redirect('/manager')
        else:
            form = AuthenticationForm(request, data=request.POST)
            return render(request, 'login.html', {
                'form': form,
                'title': 'Login',
                'error': 'Invalid credentials or permissions.'
            })
    
    form = AuthenticationForm()
    return render(request, 'login.html', {'form': form, 'title': 'Login'})


def signup(request):
    if request.method == 'POST':
        form = UserCreation(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('login'))  # Make sure your URL is named "login"
    else:
        form = UserCreation()

    return render(request, 'signup.html', {'form_data': form})

def logout_view(request):
    logout(request)
    return redirect(reverse('login'))  # Make sure your URL is named "login"