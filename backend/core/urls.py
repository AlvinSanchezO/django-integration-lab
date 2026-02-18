from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # This maps the root 'api/' to our products app urls
    path('api/', include('products.urls')),
]