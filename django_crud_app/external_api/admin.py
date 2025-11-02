"""
Admin configuration for External API app.
"""
from django.contrib import admin
from .models import ExternalUser, ExternalPost


@admin.register(ExternalUser)
class ExternalUserAdmin(admin.ModelAdmin):
    """Admin interface for ExternalUser model."""
    list_display = [
        'name', 'username', 'email', 'company_name',
        'address_city', 'synced_at'
    ]
    search_fields = ['name', 'username', 'email', 'company_name']
    list_filter = ['address_city', 'synced_at']
    readonly_fields = ['external_id', 'synced_at', 'created_at']
    ordering = ['name']


@admin.register(ExternalPost)
class ExternalPostAdmin(admin.ModelAdmin):
    """Admin interface for ExternalPost model."""
    list_display = ['title', 'user', 'synced_at', 'created_at']
    search_fields = ['title', 'body']
    list_filter = ['user', 'synced_at']
    readonly_fields = ['external_id', 'synced_at', 'created_at']
    ordering = ['-created_at']
