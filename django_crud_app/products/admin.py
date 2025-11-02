"""
Admin configuration for Products app.
"""
from django.contrib import admin
from .models import Product, Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Admin interface for Category model."""
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']
    ordering = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin interface for Product model."""
    list_display = [
        'name', 'category', 'price', 'quantity',
        'is_active', 'in_stock', 'created_at'
    ]
    list_filter = ['is_active', 'category', 'created_at']
    search_fields = ['name', 'description', 'sku']
    list_editable = ['price', 'quantity', 'is_active']
    readonly_fields = ['created_at', 'updated_at', 'total_value']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'sku')
        }),
        ('Pricing & Inventory', {
            'fields': ('price', 'quantity', 'category')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at', 'total_value'),
            'classes': ('collapse',)
        }),
    )
