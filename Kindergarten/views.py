from django.shortcuts import render
from users.models import Child


def dashboard(request):
    return render(request, 'dashboard.html')

def meals(request):
    return render(request, 'meals.html')

def serving(request):
    return render(request, 'serving.html')

def products(request):
    return render(request, 'products.html')

def reports(request):
    return render(request, 'reports.html')

def ingredients(request):
    return render(request, 'ingredients.html')

def users(request):
    return render(request, 'users.html')


def home(request):
    return render(request, 'main_home.html')

def attendance_home(request):
    children = Child.objects.all()
    return render(request, 'attendance_home.html', {'children': children})













