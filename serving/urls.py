from django.urls import path
from . import views


urlpatterns = [
    path('', views.serving_home, name='serving'),
    path('distribute/', views.distribute_meal, name='serving'),
    
    
    
]






