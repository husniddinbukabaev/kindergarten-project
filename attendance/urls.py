from django.urls import path
from . import views

urlpatterns = [
    path('', views.attendance_home, name='attendance'),
]
