"""
Django admin configuration for API models.
"""
from django.contrib import admin
from .models import Product, WeatherData


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """
    Admin interface for Product model.
    """
    list_display = ['name', 'price', 'quantity', 'category', 'is_active', 'created_at']
    list_filter = ['is_active', 'category', 'created_at']
    search_fields = ['name', 'description', 'category']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['is_active']
    ordering = ['-created_at']

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'category')
        }),
        ('Pricing & Inventory', {
            'fields': ('price', 'quantity', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(WeatherData)
class WeatherDataAdmin(admin.ModelAdmin):
    """
    Admin interface for WeatherData model.
    """
    list_display = ['city', 'country', 'temperature', 'humidity', 'description', 'fetched_at']
    list_filter = ['city', 'fetched_at']
    search_fields = ['city', 'country', 'description']
    readonly_fields = ['fetched_at']
    ordering = ['-fetched_at']

    fieldsets = (
        ('Location', {
            'fields': ('city', 'country')
        }),
        ('Temperature', {
            'fields': ('temperature', 'feels_like')
        }),
        ('Atmospheric Conditions', {
            'fields': ('humidity', 'pressure', 'wind_speed', 'clouds')
        }),
        ('Description', {
            'fields': ('description',)
        }),
        ('Timestamp', {
            'fields': ('fetched_at',)
        }),
    )
