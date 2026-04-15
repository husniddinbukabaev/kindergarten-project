
from django.db import models
from datetime import date
from inventory.models import Product 
from django.contrib.auth import get_user_model
User = get_user_model()

class Meal(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    date = models.DateField(default=date.today) 

    def __str__(self):
        return f"{self.name} ({self.date})"


class MealIngredient(models.Model):
    meal = models.ForeignKey(Meal, related_name='ingredients', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity_required = models.FloatField(help_text="Kerakli miqdor (grammda)")

    def __str__(self):
        return f"{self.quantity_required}g {self.product.name} for {self.meal.name}"



class MealServeLog(models.Model):
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    served_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    served_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.meal.name} served by {self.served_by} on {self.served_at.strftime('%Y-%m-%d %H:%M')}"




