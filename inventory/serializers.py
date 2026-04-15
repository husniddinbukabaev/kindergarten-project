from rest_framework import serializers
from .models import InventoryItem, Product

class InventoryItemSerializer(serializers.ModelSerializer):
    total_value = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )

    class Meta:
        model = InventoryItem
        fields = '__all__'  # yoki ['id', 'name', 'quantity', 'description', 'unit_price', 'total_value']


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
