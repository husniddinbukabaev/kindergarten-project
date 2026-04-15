from django.db import models
from meals.models import Meal
from django.conf import settings
from django.db import models

class ServingLog(models.Model):
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    served_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    served_at = models.DateTimeField(auto_now_add=True)
    portion_size = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.meal} served by {self.served_by} at {self.served_at.strftime('%Y-%m-%d %H:%M:%S')}"
    



