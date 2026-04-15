from django.urls import path
from . import views


app_name = 'reports'

urlpatterns = [
    path('', views.reports_home, name='home'),  
    path('serving/', views.serving_reports, name='serving_reports'),
    
]




