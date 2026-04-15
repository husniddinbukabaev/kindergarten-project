from django.contrib import admin
from .models import ServingLog

@admin.register(ServingLog)
class ServingLogAdmin(admin.ModelAdmin):
    # list_display = ('meal', 'portion_count', 'served_at')
    list_filter = ('served_at', 'meal')
    date_hierarchy = 'served_at'

