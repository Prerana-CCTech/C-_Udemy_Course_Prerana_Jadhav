from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProductViewSet,
    WeatherDataViewSet,
    SalesRecordViewSet,
    sales_analytics,
    dashboard_stats
)

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
router.register(r'weather', WeatherDataViewSet, basename='weather')
router.register(r'sales', SalesRecordViewSet, basename='sales')

urlpatterns = [
    path('', include(router.urls)),
    path('analytics/sales/', sales_analytics, name='sales-analytics'),
    path('analytics/dashboard/', dashboard_stats, name='dashboard-stats'),
]
