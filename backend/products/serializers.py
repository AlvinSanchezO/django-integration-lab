from rest_framework import serializers
from .models import Product

# Serializer to handle Product data conversion between JSON and DB
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        # We include all fields from the model
        fields = '__all__'