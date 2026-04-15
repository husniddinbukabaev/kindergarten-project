from django.contrib import admin
from .models import InventoryItem
from .models import Product

@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'quantity', 'unit_price')  
    search_fields = ('name',)                      
    list_filter = ('quantity',) 

# inventory/admin.py yoki products/admin.py

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'quantity_in_grams', 'delivered_at')
                   



