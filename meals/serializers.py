
from rest_framework import serializers
from .models import Meal, MealServeLog

class MealSerializer(serializers.ModelSerializer):
    class Meta:
        model = Meal
        fields = ['id', 'name', 'description', 'date']  

class MealServeLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = MealServeLog
        fields = ['id', 'meal', 'served_by', 'served_at']
