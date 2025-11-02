from rest_framework import serializers
from .models import Product, WeatherData, SalesRecord


class ProductSerializer(serializers.ModelSerializer):
    """
    Serializer for Product model with all CRUD operations
    """
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'quantity', 'category', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price cannot be negative")
        return value

    def validate_quantity(self, value):
        if value < 0:
            raise serializers.ValidationError("Quantity cannot be negative")
        return value


class WeatherDataSerializer(serializers.ModelSerializer):
    """
    Serializer for WeatherData model
    """
    class Meta:
        model = WeatherData
        fields = ['id', 'city', 'temperature', 'feels_like', 'humidity', 'pressure',
                  'weather_description', 'wind_speed', 'country', 'fetched_at']
        read_only_fields = ['id', 'fetched_at']


class SalesRecordSerializer(serializers.ModelSerializer):
    """
    Serializer for SalesRecord model
    """
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_category = serializers.CharField(source='product.category', read_only=True)

    class Meta:
        model = SalesRecord
        fields = ['id', 'product', 'product_name', 'product_category', 'quantity_sold',
                  'sale_price', 'total_amount', 'sale_date', 'created_at']
        read_only_fields = ['id', 'total_amount', 'created_at']

    def validate_quantity_sold(self, value):
        if value < 1:
            raise serializers.ValidationError("Quantity sold must be at least 1")
        return value
