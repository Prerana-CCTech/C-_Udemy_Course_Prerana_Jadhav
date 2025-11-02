"""
URL configuration for the project.
"""
from django.contrib import admin
from django.urls import path, include
from api.views import dashboard_view

urlpatterns = [
    path('', dashboard_view, name='dashboard'),
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
]
