from django.urls import path,include
from django.contrib.auth.views import LoginView,LogoutView
from . import forms,views

urlpatterns = [
    path('login/',LoginView.as_view(authentication_form=forms.LoginForm),name='login'),
    path('create/user/',views.CreateUser.as_view(),name='create_user'),
    path('profile/',views.edit_profile,name='profile'),
    path('',include('django.contrib.auth.urls')),
]
