from rest_framework.viewsets import ModelViewSet
from .models import InventoryItem, Product
from .serializers import InventoryItemSerializer, ProductSerializer

class InventoryItemViewSet(ModelViewSet):
    queryset = InventoryItem.objects.all()
    serializer_class = InventoryItemSerializer


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

