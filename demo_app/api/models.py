"""
Database models for the API application.
"""
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Product(models.Model):
    """
    Product model for managing inventory items.
    """
    name = models.CharField(max_length=200, help_text="Product name")
    description = models.TextField(blank=True, help_text="Product description")
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        help_text="Product price"
    )
    quantity = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0)],
        help_text="Available quantity"
    )
    category = models.CharField(max_length=100, blank=True, help_text="Product category")
    is_active = models.BooleanField(default=True, help_text="Is product active")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def __str__(self):
        return f"{self.name} - ${self.price}"

    @property
    def total_value(self):
        """Calculate total inventory value for this product."""
        return self.price * self.quantity


class WeatherData(models.Model):
    """
    Weather data model for storing information from external weather API.
    """
    city = models.CharField(max_length=100, help_text="City name")
    country = models.CharField(max_length=10, blank=True, help_text="Country code")
    temperature = models.FloatField(help_text="Temperature in Celsius")
    feels_like = models.FloatField(help_text="Feels like temperature in Celsius")
    humidity = models.IntegerField(help_text="Humidity percentage")
    pressure = models.IntegerField(help_text="Atmospheric pressure in hPa")
    description = models.CharField(max_length=200, help_text="Weather description")
    wind_speed = models.FloatField(help_text="Wind speed in m/s")
    clouds = models.IntegerField(help_text="Cloudiness percentage")
    fetched_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fetched_at']
        verbose_name = 'Weather Data'
        verbose_name_plural = 'Weather Data'

    def __str__(self):
        return f"{self.city} - {self.temperature}°C - {self.fetched_at.strftime('%Y-%m-%d %H:%M')}"
