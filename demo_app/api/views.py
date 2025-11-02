"""
API views for handling CRUD operations and third-party integrations.
"""
import requests
from django.conf import settings
from django.db.models import Sum, Avg, Count
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Product, WeatherData
from .serializers import (
    ProductSerializer,
    WeatherDataSerializer,
    WeatherFetchSerializer,
    DashboardStatsSerializer
)


class ProductViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Product CRUD operations.
    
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

    def get_queryset(self):
        """
        Optionally filter products by category or active status.
        """
        queryset = Product.objects.all()
        category = self.request.query_params.get('category', None)
        is_active = self.request.query_params.get('is_active', None)

        if category:
            queryset = queryset.filter(category__icontains=category)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')

        return queryset

    @action(detail=False, methods=['get'])
    def categories(self, request):
        """
        Get list of all product categories.
        GET /api/products/categories/
        """
        categories = Product.objects.values_list('category', flat=True).distinct()
        return Response({'categories': list(categories)})

    @action(detail=True, methods=['post'])
    def adjust_quantity(self, request, pk=None):
        """
        Adjust product quantity.
        POST /api/products/{id}/adjust_quantity/
        Body: {"adjustment": 10} or {"adjustment": -5}
        """
        product = self.get_object()
        adjustment = request.data.get('adjustment', 0)

        try:
            adjustment = int(adjustment)
            new_quantity = product.quantity + adjustment

            if new_quantity < 0:
                return Response(
                    {'error': 'Adjustment would result in negative quantity'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            product.quantity = new_quantity
            product.save()

            serializer = self.get_serializer(product)
            return Response(serializer.data)

        except (ValueError, TypeError):
            return Response(
                {'error': 'Invalid adjustment value'},
                status=status.HTTP_400_BAD_REQUEST
            )


class WeatherDataViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for viewing weather data (read-only).
    
    Provides:
    - list: GET /api/weather/
    - retrieve: GET /api/weather/{id}/
    """
    queryset = WeatherData.objects.all()
    serializer_class = WeatherDataSerializer

    def get_queryset(self):
        """
        Optionally filter weather data by city.
        """
        queryset = WeatherData.objects.all()
        city = self.request.query_params.get('city', None)

        if city:
            queryset = queryset.filter(city__icontains=city)

        return queryset


class WeatherFetchView(APIView):
    """
    View for fetching weather data from OpenWeatherMap API.
    
    POST /api/weather/fetch/
    Body: {"city": "London"}
    """

    def post(self, request):
        """
        Fetch weather data from external API and store in database.
        """
        serializer = WeatherFetchSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        city = serializer.validated_data['city']
        api_key = settings.OPENWEATHER_API_KEY

        if api_key == 'your_api_key_here':
            return Response(
                {
                    'error': 'OpenWeatherMap API key not configured',
                    'message': 'Please set OPENWEATHER_API_KEY in environment variables'
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )

        try:
            # Make request to OpenWeatherMap API
            params = {
                'q': city,
                'appid': api_key,
                'units': 'metric'
            }
            response = requests.get(
                settings.OPENWEATHER_API_URL,
                params=params,
                timeout=10
            )

            if response.status_code == 404:
                return Response(
                    {'error': f'City "{city}" not found'},
                    status=status.HTTP_404_NOT_FOUND
                )

            if response.status_code != 200:
                return Response(
                    {'error': 'Failed to fetch weather data from external API'},
                    status=status.HTTP_502_BAD_GATEWAY
                )

            data = response.json()

            # Create WeatherData object
            weather_data = WeatherData.objects.create(
                city=data['name'],
                country=data['sys'].get('country', ''),
                temperature=data['main']['temp'],
                feels_like=data['main']['feels_like'],
                humidity=data['main']['humidity'],
                pressure=data['main']['pressure'],
                description=data['weather'][0]['description'],
                wind_speed=data['wind']['speed'],
                clouds=data['clouds']['all']
            )

            serializer = WeatherDataSerializer(weather_data)
            return Response(
                {
                    'message': f'Weather data for {city} fetched successfully',
                    'data': serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        except requests.exceptions.Timeout:
            return Response(
                {'error': 'Request to weather API timed out'},
                status=status.HTTP_504_GATEWAY_TIMEOUT
            )
        except requests.exceptions.RequestException as e:
            return Response(
                {'error': f'Failed to connect to weather API: {str(e)}'},
                status=status.HTTP_502_BAD_GATEWAY
            )
        except KeyError as e:
            return Response(
                {'error': f'Unexpected API response format: missing {str(e)}'},
                status=status.HTTP_502_BAD_GATEWAY
            )
        except Exception as e:
            return Response(
                {'error': f'An unexpected error occurred: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


@api_view(['GET'])
def dashboard_stats(request):
    """
    Get statistics for dashboard visualization.
    
    GET /api/dashboard/stats/
    """
    # Product statistics
    products = Product.objects.all()
    total_products = products.count()
    active_products = products.filter(is_active=True).count()
    inactive_products = products.filter(is_active=False).count()

    # Calculate inventory value
    total_inventory_value = sum(
        product.price * product.quantity for product in products
    ) if total_products > 0 else 0

    # Calculate average price
    avg_price = products.aggregate(Avg('price'))['price__avg'] or 0

    # Total quantity
    total_quantity = products.aggregate(Sum('quantity'))['quantity__sum'] or 0

    # Products by category
    products_by_category = list(
        products.values('category')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

    # Weather data statistics
    weather_data = WeatherData.objects.all()[:10]
    recent_weather_data = [
        {
            'city': wd.city,
            'temperature': wd.temperature,
            'humidity': wd.humidity,
            'description': wd.description,
            'fetched_at': wd.fetched_at.isoformat()
        }
        for wd in weather_data
    ]

    weather_cities_count = WeatherData.objects.values('city').distinct().count()

    stats = {
        'total_products': total_products,
        'total_inventory_value': round(total_inventory_value, 2),
        'average_price': round(avg_price, 2),
        'total_quantity': total_quantity,
        'active_products': active_products,
        'inactive_products': inactive_products,
        'products_by_category': products_by_category,
        'recent_weather_data': recent_weather_data,
        'weather_cities_count': weather_cities_count
    }

    serializer = DashboardStatsSerializer(stats)
    return Response(serializer.data)
