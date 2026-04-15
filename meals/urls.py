from django.urls import path
from . import views

app_name = 'meals'

urlpatterns = [
    path('', views.meal_list, name='meal_list'),
    path('add/', views.add_meal, name='add_meal'),
    path('<int:meal_id>/edit/', views.edit_meal, name='edit_meal'),
    path('<int:meal_id>/delete/', views.delete_meal, name='delete_meal'),
    path('<int:meal_id>/portion/', views.meal_portion_view, name='meal_portion'),
]







