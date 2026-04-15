from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='main'),
    path('products/', views.products_view, name='products'),
    path('reserve/', views.reserve_view, name='reserve'),
    path('notifications/', views.notifications_view, name='notifications'),
    path('cooked-portions/', views.cooked_portions_view, name='cooked_portions'),
    path('contact/', views.contact_view, name='contact'),
    path('thank-you/', views.thank_you_view, name='thank_you'),
    path('contact/send/', views.contact_send, name='contact_send'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    

      
]



