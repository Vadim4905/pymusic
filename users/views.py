from django.shortcuts import render, redirect

from home import models,forms

from .forms import  CustomUserCreationForm

from django.views.generic import CreateView, View ,DetailView, ListView,TemplateView
from django.contrib.auth.views import LoginView,LogoutView
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login, logout
from django.http import HttpResponse
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.dispatch import receiver
from django.db.models.signals import post_save
from django.contrib.auth.models import  Group

from home.views import GroupRequiredMixin
from pymusic import settings
import smtplib
import ssl




class RegisterView(CreateView):
    template_name = "users/register.html"
    form_class = CustomUserCreationForm
    
    def form_valid(self, form: CustomUserCreationForm):
        user = form.save()
        login(self.request, user)
        return redirect("/")



class CustomLoginView(LoginView):
    template_name = "users/login.html"
    form_class = AuthenticationForm
    
class CustomLogoutView(LogoutView):
    template_name = "users/logout.html"


class UserView(GroupRequiredMixin,DetailView):
    template_name = 'users/profile.html'
    model = get_user_model()
    group_required = 'admin'

class ProfileView(LoginRequiredMixin,TemplateView):
    template_name = 'users/profile.html'


# @receiver(post_save, sender=get_user_model())
# def assign_to_group(sender, instance, created, **kwargs):
#     if created:
#         group = Group.objects.get(name='visitor')
#         instance.groups.add(group)

