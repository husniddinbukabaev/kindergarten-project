from django.urls import path
from . import views

urlpatterns = [
    path('', views.users_view, name='users'),  
    path('delete/<int:user_id>/', views.delete_user, name='delete_user'),
]
