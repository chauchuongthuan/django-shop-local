# views.py
from django.views import View
from django.views.generic import ListView
from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import render,redirect
from django.shortcuts import render, redirect, get_object_or_404
import os
from django.utils import timezone

class HomeView(ListView):
    template_name = 'home.html'
    context_object_name = 'home'
    def get_queryset(self):
        pass

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context