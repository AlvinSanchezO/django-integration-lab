from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet

# We use a DefaultRouter to automatically generate CRUD URLs
router = DefaultRouter()
router.register(r'products', ProductViewSet)

# The API URLs are now determined by the router
urlpatterns = [
    path('', include(router.urls)),
]