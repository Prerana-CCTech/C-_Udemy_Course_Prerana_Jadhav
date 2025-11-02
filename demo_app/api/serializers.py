"""
Serializers for API models using Django REST Framework.
"""
from rest_framework import serializers
from .models import Product, WeatherData


class ProductSerializer(serializers.ModelSerializer):
    """
    Serializer for Product model with all CRUD operations.
    """
    total_value = serializers.ReadOnlyField()

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'description',
            'price',
            'quantity',
            'category',
            'is_active',
            'total_value',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'total_value']

    def validate_price(self, value):
        """Ensure price is positive."""
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value

    def validate_quantity(self, value):
        """Ensure quantity is non-negative."""
        if value < 0:
            raise serializers.ValidationError("Quantity cannot be negative.")
        return value


class WeatherDataSerializer(serializers.ModelSerializer):
    """
    Serializer for WeatherData model.
    """
    class Meta:
        model = WeatherData
        fields = [
            'id',
            'city',
            'country',
            'temperature',
            'feels_like',
            'humidity',
            'pressure',
            'description',
            'wind_speed',
            'clouds',
            'fetched_at'
        ]
        read_only_fields = ['id', 'fetched_at']


class WeatherFetchSerializer(serializers.Serializer):
    """
    Serializer for weather fetch request.
    """
    city = serializers.CharField(
        max_length=100,
        required=True,
        help_text="City name to fetch weather data for"
    )

    def validate_city(self, value):
        """Ensure city name is not empty."""
        if not value.strip():
            raise serializers.ValidationError("City name cannot be empty.")
        return value.strip()


class DashboardStatsSerializer(serializers.Serializer):
    """
    Serializer for dashboard statistics.
    """
    total_products = serializers.IntegerField()
    total_inventory_value = serializers.DecimalField(max_digits=15, decimal_places=2)
    average_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    total_quantity = serializers.IntegerField()
    active_products = serializers.IntegerField()
    inactive_products = serializers.IntegerField()
    products_by_category = serializers.ListField()
    recent_weather_data = serializers.ListField()
    weather_cities_count = serializers.IntegerField()
