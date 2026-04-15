from django.db import models
from meals.models import Meal

class Report(models.Model):
    title = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)



class Serving(models.Model):
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    date = models.DateField()
    comment = models.TextField(blank=True)

    def __str__(self):
        return f"{self.meal.name} - {self.quantity} porsiya ({self.date})"


