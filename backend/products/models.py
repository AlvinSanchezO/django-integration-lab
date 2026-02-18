from django.db import models

# Product model to store items in our database
class Product(models.Model):
    # The name of the product
    name = models.CharField(max_length=100)
    # A brief description of the item
    description = models.TextField(blank=True)
    # Price with up to 10 digits and 2 decimals
    price = models.DecimalField(max_digits=10, decimal_places=2)
    # Current stock quantity
    stock = models.IntegerField(default=0)
    # Timestamp when the product was created
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name