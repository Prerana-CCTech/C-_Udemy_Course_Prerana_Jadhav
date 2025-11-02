from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from django.db.models import Sum, Count, Avg
from django.conf import settings
from django.shortcuts import render
import requests
from datetime import datetime, timedelta

from .models import Product, WeatherData, SalesRecord
from .serializers import ProductSerializer, WeatherDataSerializer, SalesRecordSerializer


class ProductViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Product CRUD operations

    Provides:
    - list: GET /api/products/
    - create: POST /api/products/
    - retrieve: GET /api/products/{id}/
    - update: PUT /api/products/{id}/
    - partial_update: PATCH /api/products/{id}/
    - destroy: DELETE /api/products/{id}/
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            {
                'message': 'Product created successfully',
                'data': serializer.data
            },
            status=status.HTTP_201_CREATED
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(
            {
                'message': 'Product updated successfully',
                'data': serializer.data
            }
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {'message': 'Product deleted successfully'},
            status=status.HTTP_204_NO_CONTENT
        )

    @action(detail=False, methods=['get'])
    def by_category(self, request):
        """
        Custom endpoint to get products by category
        GET /api/products/by_category/?category=Electronics
        """
        category = request.query_params.get('category', None)
        if category:
            products = self.queryset.filter(category__icontains=category)
            serializer = self.get_serializer(products, many=True)
            return Response(serializer.data)
        return Response(
            {'error': 'Category parameter is required'},
            status=status.HTTP_400_BAD_REQUEST
        )


class WeatherDataViewSet(viewsets.ModelViewSet):
    """
    ViewSet for WeatherData
    """
    queryset = WeatherData.objects.all()
    serializer_class = WeatherDataSerializer

    @action(detail=False, methods=['get'])
    def fetch_weather(self, request):
        """
        Fetch weather data from OpenWeatherMap API and store it
        GET /api/weather/fetch_weather/?city=London
        """
        city = request.query_params.get('city', 'London')
        api_key = settings.OPENWEATHER_API_KEY

        if not api_key:
            return Response(
                {'error': 'OpenWeatherMap API key not configured'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        try:
            url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()

            weather_data = WeatherData.objects.create(
                city=data['name'],
                temperature=data['main']['temp'],
                feels_like=data['main']['feels_like'],
                humidity=data['main']['humidity'],
                pressure=data['main']['pressure'],
                weather_description=data['weather'][0]['description'],
                wind_speed=data['wind']['speed'],
                country=data['sys']['country']
            )

            serializer = self.get_serializer(weather_data)
            return Response(
                {
                    'message': 'Weather data fetched and stored successfully',
                    'data': serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        except requests.exceptions.RequestException as e:
            return Response(
                {'error': f'Failed to fetch weather data: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        except KeyError as e:
            return Response(
                {'error': f'Invalid response from weather API: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class SalesRecordViewSet(viewsets.ModelViewSet):
    """
    ViewSet for SalesRecord CRUD operations
    """
    queryset = SalesRecord.objects.all()
    serializer_class = SalesRecordSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(
            {
                'message': 'Sales record created successfully',
                'data': serializer.data
            },
            status=status.HTTP_201_CREATED
        )


@api_view(['GET'])
def sales_analytics(request):
    """
    Analytics endpoint for data visualization
    GET /api/analytics/sales/

    Returns:
    - Total sales by product
    - Sales trends over time
    - Category-wise sales
    - Top selling products
    """
    # Total sales by product
    sales_by_product = SalesRecord.objects.values(
        'product__name', 'product__category'
    ).annotate(
        total_quantity=Sum('quantity_sold'),
        total_revenue=Sum('total_amount'),
        avg_price=Avg('sale_price')
    ).order_by('-total_revenue')

    # Sales over last 30 days
    thirty_days_ago = datetime.now().date() - timedelta(days=30)
    sales_trend = SalesRecord.objects.filter(
        sale_date__gte=thirty_days_ago
    ).values('sale_date').annotate(
        daily_sales=Sum('total_amount'),
        daily_quantity=Sum('quantity_sold')
    ).order_by('sale_date')

    # Category-wise sales
    category_sales = SalesRecord.objects.values(
        'product__category'
    ).annotate(
        total_sales=Sum('total_amount'),
        total_quantity=Sum('quantity_sold')
    ).order_by('-total_sales')

    # Top 5 selling products
    top_products = SalesRecord.objects.values(
        'product__name'
    ).annotate(
        total_quantity=Sum('quantity_sold')
    ).order_by('-total_quantity')[:5]

    return Response({
        'sales_by_product': list(sales_by_product),
        'sales_trend': list(sales_trend),
        'category_sales': list(category_sales),
        'top_products': list(top_products),
    })


@api_view(['GET'])
def dashboard_stats(request):
    """
    Dashboard statistics endpoint
    GET /api/analytics/dashboard/
    """
    total_products = Product.objects.count()
    total_sales_records = SalesRecord.objects.count()
    total_revenue = SalesRecord.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    total_items_sold = SalesRecord.objects.aggregate(Sum('quantity_sold'))['quantity_sold__sum'] or 0

    return Response({
        'total_products': total_products,
        'total_sales_records': total_sales_records,
        'total_revenue': float(total_revenue),
        'total_items_sold': total_items_sold,
    })


def dashboard_view(request):
    """
    Render the dashboard HTML page
    """
    return render(request, 'dashboard.html')
