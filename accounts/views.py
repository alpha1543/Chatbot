from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from .forms import SignUpForm, EmailAuthForm

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('chat:chat_home')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('chat:chat_home')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})

class EmailLoginView(LoginView):
    authentication_form = EmailAuthForm
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

def logout_view(request):
    logout(request)
    return redirect('login')

def profile_view(request):
    return render(request, 'accounts/profile.html')
