from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Product(models.Model):
    """
    Product model for CRUD operations
    """
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    quantity = models.IntegerField(validators=[MinValueValidator(0)])
    category = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class WeatherData(models.Model):
    """
    Model to store weather data fetched from third-party API
    """
    city = models.CharField(max_length=100)
    temperature = models.FloatField()
    feels_like = models.FloatField()
    humidity = models.IntegerField()
    pressure = models.IntegerField()
    weather_description = models.CharField(max_length=200)
    wind_speed = models.FloatField()
    country = models.CharField(max_length=10)
    fetched_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fetched_at']
        verbose_name_plural = 'Weather Data'

    def __str__(self):
        return f"{self.city}, {self.country} - {self.temperature}°C"


class SalesRecord(models.Model):
    """
    Sales record model for data visualization
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sales')
    quantity_sold = models.IntegerField(validators=[MinValueValidator(1)])
    sale_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    sale_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-sale_date']

    def __str__(self):
        return f"{self.product.name} - {self.quantity_sold} units on {self.sale_date}"

    def save(self, *args, **kwargs):
        self.total_amount = self.quantity_sold * self.sale_price
        super().save(*args, **kwargs)
