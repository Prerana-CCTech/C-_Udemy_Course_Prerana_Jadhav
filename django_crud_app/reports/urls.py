"""
URL routing for Reports and Dashboard.
"""
from django.urls import path
from .views import (
    product_statistics,
    external_data_statistics,
    combined_statistics,
    dashboard_view
)

urlpatterns = [
    path('statistics/products/', product_statistics, name='product-statistics'),
    path('statistics/external/', external_data_statistics, name='external-statistics'),
    path('statistics/combined/', combined_statistics, name='combined-statistics'),
    path('dashboard/', dashboard_view, name='dashboard'),
]
