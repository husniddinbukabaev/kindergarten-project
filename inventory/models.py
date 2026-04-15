from django.db import models

class InventoryItem(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def total_value(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return self.name
    


class Product(models.Model):
    name = models.CharField(max_length=100)
    quantity_in_grams = models.FloatField()
    delivered_at = models.DateTimeField()

    def __str__(self):
        return self.name












