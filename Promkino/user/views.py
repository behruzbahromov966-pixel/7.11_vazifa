from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import RegisterForm, AuthenticationForm
# Create your views here.

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'You are sucsessfully created accaunt!!!')
            return redirect('home')
    else:
        form = RegisterForm()
    context = {
        'form': form
    }

    return render(request, 'user/register.html', context)

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'You are succesfully logged in your accaunt!!!')
            return redirect('home')
    else:
        form = AuthenticationForm()
    context = {
        'form': form
    }

    return render(request, 'user/register.html', context)

@login_required(login_url='login_view')
def logout_view(request):
    logout(request)
    messages.warning(request, 'You are logged out!!!')
    return redirect('login_view')