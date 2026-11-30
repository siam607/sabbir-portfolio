# from django.shortcuts import render

# Create your views here.
# main_app/views.py
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello from main_app! Welcome to your Django project.")
