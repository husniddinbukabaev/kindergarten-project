from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .viewsets import InventoryItemViewSet, ProductViewSet

router = DefaultRouter()
router.register(r'inventory-items', InventoryItemViewSet)
router.register(r'products', ProductViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
