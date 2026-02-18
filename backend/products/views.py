from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer

# ViewSet to handle all CRUD logic automatically
class ProductViewSet(viewsets.ModelViewSet):
    # Queryset defines which data to retrieve
    queryset = Product.objects.all()
    # Serializer defines how to format the data
    serializer_class = ProductSerializer