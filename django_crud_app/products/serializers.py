"""
Serializers for Product API.
"""
from rest_framework import serializers
from .models import Product, Category


class CategorySerializer(serializers.ModelSerializer):
    """Serializer for Category model."""
    product_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'product_count', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

    def get_product_count(self, obj):
        """Get count of products in this category."""
        return obj.products.count()


class ProductSerializer(serializers.ModelSerializer):
    """Serializer for Product model."""
    category_name = serializers.CharField(source='category.name', read_only=True)
    total_value = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        read_only=True
    )
    in_stock = serializers.BooleanField(read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'price', 'quantity',
            'category', 'category_name', 'sku', 'is_active',
            'total_value', 'in_stock', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def validate_price(self, value):
        """Validate that price is positive."""
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value

    def validate_quantity(self, value):
        """Validate that quantity is non-negative."""
        if value < 0:
            raise serializers.ValidationError("Quantity cannot be negative.")
        return value


class ProductCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating products."""
    
    class Meta:
        model = Product
        fields = [
            'name', 'description', 'price', 'quantity',
            'category', 'sku', 'is_active'
        ]


class ProductUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating products."""
    
    class Meta:
        model = Product
        fields = [
            'name', 'description', 'price', 'quantity',
            'category', 'sku', 'is_active'
        ]
        extra_kwargs = {
            'name': {'required': False},
            'price': {'required': False},
        }
