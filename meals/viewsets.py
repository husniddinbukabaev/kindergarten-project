from rest_framework import viewsets, permissions
from .models import Meal, MealServeLog
from .serializers import MealSerializer, MealServeLogSerializer

class MealViewSet(viewsets.ModelViewSet):
    queryset = Meal.objects.all()
    serializer_class = MealSerializer
    permission_classes = [permissions.AllowAny]

class MealServeLogViewSet(viewsets.ModelViewSet):
    queryset = MealServeLog.objects.all()
    serializer_class = MealServeLogSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        serializer.save(served_by=self.request.user)


