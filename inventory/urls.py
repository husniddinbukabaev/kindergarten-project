from django.urls import path
from . import views


app_name = 'inventory'


from .views import add_item_view 

urlpatterns = [
    path('', views.inventory_list, name='inventory_list'),
    path('add/', add_item_view, name='add_item'),  
    path('edit/<int:item_id>/', views.edit_item, name='edit_item'),
    path('delete/<int:item_id>/', views.delete_item, name='delete_item'),
]







