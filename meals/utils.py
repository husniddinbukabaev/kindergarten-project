from .models import Meal, MealServeLog
from inventory.models import Product
from django.utils import timezone
from django.db import transaction

def serve_meal(meal: Meal, user) -> str:
    with transaction.atomic():
        for ing in meal.ingredients.all():
            try:
                product = Product.objects.get(name=ing.ingredient.name)
            except Product.DoesNotExist:
                return f"{ing.ingredient.name} omborda yo‘q!"

            if product.quantity_in_grams < ing.amount_in_grams:
                return f"{ing.ingredient.name} yetarli emas! ({product.quantity_in_grams}g mavjud, {ing.amount_in_grams}g kerak)"

           
            product.quantity_in_grams -= ing.amount_in_grams
            product.save()

        
        MealServeLog.objects.create(
            meal=meal,
            served_by=user,
            served_at=timezone.now()
        )

        return "Ovqat muvaffaqiyatli berildi!"
    
def calculate_ingredients_for_portions(meal, child_count):
    """
    meal - Meal modeli obyekti, ichida ingredientlar va ulardan qancha kerakligi bor deb hisoblaymiz
    child_count - bolalar soni, ya'ni porsiyalar soni

    Funksiya har bir ingredientdan qancha kerakligini hisoblab beradi.
    """

    ingredients_needed = {}

    for ingredient in meal.ingredients.all():
        
        total_quantity = ingredient.quantity_per_portion * child_count
        ingredients_needed[ingredient.name] = total_quantity

    return ingredients_needed

