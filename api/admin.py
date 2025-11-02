from django.contrib import admin
from .models import Product, WeatherData, SalesRecord


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'quantity', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['name', 'description', 'category']


@admin.register(WeatherData)
class WeatherDataAdmin(admin.ModelAdmin):
    list_display = ['city', 'country', 'temperature', 'humidity', 'fetched_at']
    list_filter = ['city', 'country', 'fetched_at']
    search_fields = ['city', 'country']


@admin.register(SalesRecord)
class SalesRecordAdmin(admin.ModelAdmin):
    list_display = ['product', 'quantity_sold', 'sale_price', 'total_amount', 'sale_date']
    list_filter = ['sale_date', 'product']
    search_fields = ['product__name']
    date_hierarchy = 'sale_date'
