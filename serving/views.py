from django.shortcuts import render, redirect
from meals.models import Meal

def serving_home(request):
    return render(request, 'serving/serving.html')


def distribute_meal(request):
    meals = Meal.objects.all()

    if request.method == "POST":
        meal_id = request.POST.get("meal_id")
        quantity = request.POST.get("quantity")
        date = request.POST.get("date")
        
        
        print("MEAL:", meal_id)
        print("QTY:", quantity)
        print("DATE:", date)

        return redirect('reports:home')  

    return render(request, 'serving/serving.html', {'meals': meals})



















