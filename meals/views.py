from django.shortcuts import render, redirect, get_object_or_404
from .models import Meal
from .forms import MealForm  

def meal_list(request):
    meals = Meal.objects.all()
    return render(request, 'meal_list.html', {'meals': meals})

def add_meal(request):
    if request.method == 'POST':
        form = MealForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('meals:meal_list')
    else:
        form = MealForm()
    return render(request, 'add_meal.html', {'form': form, 'title': 'Add Meal'})



def edit_meal(request, meal_id):
    meal = get_object_or_404(Meal, id=meal_id)
    if request.method == 'POST':
        form = MealForm(request.POST, instance=meal)
        if form.is_valid():
            form.save()
            return redirect('meals:meal_list')
    else:
        form = MealForm(instance=meal)
    return render(request, 'add_meal.html', {'form': form, 'title': 'Edit Meal'})

def delete_meal(request, meal_id):
    meal = get_object_or_404(Meal, id=meal_id)
    if request.method == 'POST':
        meal.delete()
        return redirect('meals:meal_list')
    return render(request, 'meal_confirm_delete.html', {'meal': meal})

def meal_portion_view(request, meal_id):
    # bu yerda funksiyaning logikasi bo'lishi kerak
    pass

from rest_framework import viewsets, permissions
from .models import Meal, MealServeLog
from .serializers import MealSerializer, MealServeLogSerializer
from rest_framework.response import Response
from rest_framework import status

class MealViewSet(viewsets.ModelViewSet):
    queryset = Meal.objects.all().order_by('-date')
    serializer_class = MealSerializer
    permission_classes = [permissions.AllowAny]

class MealServeLogViewSet(viewsets.ModelViewSet):
    queryset = MealServeLog.objects.all().order_by('-served_at')
    serializer_class = MealServeLogSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        serializer.save(served_by=self.request.user)

