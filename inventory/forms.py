from django import forms
from .models import InventoryItem
from .models import Product


class InventoryItemForm(forms.ModelForm):
    
    class Meta:
        model = InventoryItem
        fields = ['name', 'quantity', 'unit_price']
