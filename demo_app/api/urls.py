"""
URL routing for API endpoints.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProductViewSet,
    WeatherDataViewSet,
    WeatherFetchView,
    dashboard_stats
)

# Create router and register viewsets
router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'weather', WeatherDataViewSet, basename='weather')

urlpatterns = [
    # Router URLs (includes all CRUD endpoints)
    path('', include(router.urls)),
    
    # Custom endpoints
    path('weather/fetch/', WeatherFetchView.as_view(), name='weather-fetch'),
    path('dashboard/stats/', dashboard_stats, name='dashboard-stats'),
]
