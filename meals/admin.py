from django.contrib import admin
from .models import Meal, MealIngredient

from django.utils.html import format_html
from django.urls import path
from django.shortcuts import redirect
from django.contrib import messages
from .utils import serve_meal



class MealIngredientInline(admin.TabularInline):
    model = MealIngredient
    extra = 1


admin.site.register(MealIngredient)


@admin.register(Meal)
class MealAdmin(admin.ModelAdmin):
    list_display = ('name', 'serve_meal_button')
    inlines = [MealIngredientInline]

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:meal_id>/serve/', self.admin_site.admin_view(self.serve_meal_view), name='serve-meal'),
        ]
        return custom_urls + urls

    def serve_meal_button(self, obj):
        return format_html('<a class="button" href="{}">Ovqat berish</a>', f"{obj.id}/serve/")
    serve_meal_button.short_description = 'Amal'
    serve_meal_button.allow_tags = True

    def serve_meal_view(self, request, meal_id):
        meal = Meal.objects.get(pk=meal_id)
        result = serve_meal(meal, request.user)
        messages.info(request, result)
        return redirect(request.META.get('HTTP_REFERER', '/admin/'))




