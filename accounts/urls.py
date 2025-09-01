from django.urls import path
from django.contrib.auth import views as auth_views
from .views import signup_view, EmailLoginView, logout_view, profile_view

urlpatterns = [
    path('signup/', signup_view, name='signup'),
    path('login/', EmailLoginView.as_view(), name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
]
