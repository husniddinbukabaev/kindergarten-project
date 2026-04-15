from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .viewsets import MealViewSet, MealServeLogViewSet

router = DefaultRouter()
router.register(r'meals', MealViewSet, basename='meal')
router.register(r'serve-logs', MealServeLogViewSet, basename='serve-log')

urlpatterns = [
    path('', include(router.urls)), 
]
