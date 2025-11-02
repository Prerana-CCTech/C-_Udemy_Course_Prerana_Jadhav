"""
Views for reports and data visualization.
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
from django.db.models import Sum, Count, Avg, Max, Min, Q
from django.db.models.functions import TruncDate
from products.models import Product, Category
from external_api.models import ExternalUser, ExternalPost
from decimal import Decimal


@api_view(['GET'])
def product_statistics(request):
    """
    Get comprehensive product statistics.
    Returns aggregated data suitable for visualization.
    """
    # Overall statistics
    total_products = Product.objects.filter(is_active=True).count()
    total_inventory_value = Product.objects.filter(is_active=True).aggregate(
        total=Sum('price') * Sum('quantity')
    )
    
    # Calculate total inventory value properly
    inventory_value = sum(
        product.price * product.quantity 
        for product in Product.objects.filter(is_active=True)
    )
    
    # Price statistics
    price_stats = Product.objects.filter(is_active=True).aggregate(
        avg_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )
    
    # Stock statistics
    stock_stats = Product.objects.filter(is_active=True).aggregate(
        total_quantity=Sum('quantity'),
        avg_quantity=Avg('quantity')
    )
    
    in_stock_count = Product.objects.filter(is_active=True, quantity__gt=0).count()
    out_of_stock_count = Product.objects.filter(is_active=True, quantity=0).count()
    low_stock_count = Product.objects.filter(
        is_active=True, 
        quantity__gt=0, 
        quantity__lt=10
    ).count()
    
    # Category breakdown
    category_stats = Category.objects.annotate(
        product_count=Count('products', filter=Q(products__is_active=True)),
        total_value=Sum('products__price', filter=Q(products__is_active=True))
    ).values('name', 'product_count', 'total_value')
    
    # Top products by value
    top_products = Product.objects.filter(is_active=True).order_by('-price')[:5].values(
        'name', 'price', 'quantity', 'category__name'
    )
    
    # Recent products
    recent_products = Product.objects.filter(is_active=True).order_by('-created_at')[:5].values(
        'name', 'price', 'quantity', 'created_at'
    )
    
    return Response({
        'overview': {
            'total_products': total_products,
            'total_inventory_value': float(inventory_value),
            'in_stock': in_stock_count,
            'out_of_stock': out_of_stock_count,
            'low_stock': low_stock_count,
        },
        'price_statistics': {
            'average': float(price_stats['avg_price'] or 0),
            'maximum': float(price_stats['max_price'] or 0),
            'minimum': float(price_stats['min_price'] or 0),
        },
        'stock_statistics': {
            'total_quantity': stock_stats['total_quantity'] or 0,
            'average_quantity': float(stock_stats['avg_quantity'] or 0),
        },
        'category_breakdown': list(category_stats),
        'top_products': list(top_products),
        'recent_products': list(recent_products),
    })


@api_view(['GET'])
def external_data_statistics(request):
    """
    Get statistics for external API data.
    """
    total_users = ExternalUser.objects.count()
    total_posts = ExternalPost.objects.count()
    
    # Users by city
    users_by_city = ExternalUser.objects.values('address_city').annotate(
        count=Count('id')
    ).order_by('-count')[:10]
    
    # Posts per user
    posts_per_user = ExternalUser.objects.annotate(
        post_count=Count('posts')
    ).values('name', 'email', 'post_count').order_by('-post_count')[:10]
    
    # Recent synced users
    recent_users = ExternalUser.objects.order_by('-synced_at')[:5].values(
        'name', 'email', 'company_name', 'synced_at'
    )
    
    return Response({
        'overview': {
            'total_users': total_users,
            'total_posts': total_posts,
            'average_posts_per_user': total_posts / total_users if total_users > 0 else 0,
        },
        'users_by_city': list(users_by_city),
        'top_contributors': list(posts_per_user),
        'recent_users': list(recent_users),
    })


@api_view(['GET'])
def combined_statistics(request):
    """
    Get combined statistics from all data sources.
    """
    product_stats = product_statistics(request).data
    external_stats = external_data_statistics(request).data
    
    return Response({
        'products': product_stats,
        'external_data': external_stats,
        'summary': {
            'total_products': product_stats['overview']['total_products'],
            'total_external_users': external_stats['overview']['total_users'],
            'total_external_posts': external_stats['overview']['total_posts'],
            'inventory_value': product_stats['overview']['total_inventory_value'],
        }
    })


def dashboard_view(request):
    """
    Render the dashboard with data visualizations.
    """
    # Get statistics for the dashboard
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.annotate(
        product_count=Count('products', filter=Q(products__is_active=True))
    )
    
    # Prepare data for charts
    category_labels = [cat.name for cat in categories if cat.product_count > 0]
    category_data = [cat.product_count for cat in categories if cat.product_count > 0]
    
    # Stock status data
    in_stock = Product.objects.filter(is_active=True, quantity__gt=0).count()
    out_of_stock = Product.objects.filter(is_active=True, quantity=0).count()
    
    # Price distribution
    price_ranges = {
        '0-50': Product.objects.filter(is_active=True, price__lt=50).count(),
        '50-100': Product.objects.filter(is_active=True, price__gte=50, price__lt=100).count(),
        '100-200': Product.objects.filter(is_active=True, price__gte=100, price__lt=200).count(),
        '200+': Product.objects.filter(is_active=True, price__gte=200).count(),
    }
    
    context = {
        'total_products': products.count(),
        'total_categories': categories.count(),
        'in_stock': in_stock,
        'out_of_stock': out_of_stock,
        'category_labels': category_labels,
        'category_data': category_data,
        'price_ranges': price_ranges,
        'total_users': ExternalUser.objects.count(),
        'total_posts': ExternalPost.objects.count(),
    }
    
    return render(request, 'dashboard.html', context)
