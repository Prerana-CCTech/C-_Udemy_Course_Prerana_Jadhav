"""
Views for External API integration.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from django.db import transaction
from .models import ExternalUser, ExternalPost
from .serializers import (
    ExternalUserSerializer,
    ExternalPostSerializer,
    ExternalAPIResponseSerializer
)
from .services import JSONPlaceholderService


class ExternalUserViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for viewing synced external users.
    Read-only as data comes from external API.
    """
    queryset = ExternalUser.objects.all()
    serializer_class = ExternalUserSerializer
    
    @action(detail=False, methods=['post'])
    def sync(self, request):
        """Sync users from external API to database."""
        service = JSONPlaceholderService()
        users_data = service.get_users()
        
        if not users_data:
            return Response(
                {
                    'success': False,
                    'message': 'Failed to fetch users from external API'
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        
        synced_count = 0
        updated_count = 0
        
        with transaction.atomic():
            for user_data in users_data:
                user_obj, created = ExternalUser.objects.update_or_create(
                    external_id=user_data['id'],
                    defaults={
                        'name': user_data.get('name', ''),
                        'username': user_data.get('username', ''),
                        'email': user_data.get('email', ''),
                        'phone': user_data.get('phone', ''),
                        'website': user_data.get('website', ''),
                        'company_name': user_data.get('company', {}).get('name', ''),
                        'company_catchphrase': user_data.get('company', {}).get('catchPhrase', ''),
                        'address_street': user_data.get('address', {}).get('street', ''),
                        'address_city': user_data.get('address', {}).get('city', ''),
                        'address_zipcode': user_data.get('address', {}).get('zipcode', ''),
                    }
                )
                
                if created:
                    synced_count += 1
                else:
                    updated_count += 1
        
        return Response({
            'success': True,
            'message': f'Successfully synced {synced_count} new users and updated {updated_count} existing users',
            'synced': synced_count,
            'updated': updated_count,
            'total': synced_count + updated_count
        })


class ExternalPostViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for viewing synced external posts.
    Read-only as data comes from external API.
    """
    queryset = ExternalPost.objects.select_related('user').all()
    serializer_class = ExternalPostSerializer
    
    @action(detail=False, methods=['post'])
    def sync(self, request):
        """Sync posts from external API to database."""
        service = JSONPlaceholderService()
        posts_data = service.get_posts()
        
        if not posts_data:
            return Response(
                {
                    'success': False,
                    'message': 'Failed to fetch posts from external API'
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        
        synced_count = 0
        updated_count = 0
        
        with transaction.atomic():
            for post_data in posts_data:
                # Try to find the corresponding user
                user = None
                try:
                    user = ExternalUser.objects.get(external_id=post_data['userId'])
                except ExternalUser.DoesNotExist:
                    pass
                
                post_obj, created = ExternalPost.objects.update_or_create(
                    external_id=post_data['id'],
                    defaults={
                        'user': user,
                        'title': post_data.get('title', ''),
                        'body': post_data.get('body', ''),
                    }
                )
                
                if created:
                    synced_count += 1
                else:
                    updated_count += 1
        
        return Response({
            'success': True,
            'message': f'Successfully synced {synced_count} new posts and updated {updated_count} existing posts',
            'synced': synced_count,
            'updated': updated_count,
            'total': synced_count + updated_count
        })


@api_view(['GET'])
def fetch_external_users(request):
    """Fetch users directly from external API without saving."""
    service = JSONPlaceholderService()
    user_id = request.query_params.get('id', None)
    
    if user_id:
        try:
            user_id = int(user_id)
            users_data = service.get_users(user_id=user_id)
        except ValueError:
            return Response(
                {'error': 'Invalid user ID'},
                status=status.HTTP_400_BAD_REQUEST
            )
    else:
        users_data = service.get_users()
    
    if users_data is None:
        return Response(
            {'error': 'Failed to fetch data from external API'},
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )
    
    return Response({
        'success': True,
        'count': len(users_data),
        'data': users_data
    })


@api_view(['GET'])
def fetch_external_posts(request):
    """Fetch posts directly from external API without saving."""
    service = JSONPlaceholderService()
    post_id = request.query_params.get('id', None)
    user_id = request.query_params.get('user_id', None)
    
    try:
        if post_id:
            post_id = int(post_id)
            posts_data = service.get_posts(post_id=post_id)
        elif user_id:
            user_id = int(user_id)
            posts_data = service.get_posts(user_id=user_id)
        else:
            posts_data = service.get_posts()
    except ValueError:
        return Response(
            {'error': 'Invalid ID parameter'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    if posts_data is None:
        return Response(
            {'error': 'Failed to fetch data from external API'},
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )
    
    return Response({
        'success': True,
        'count': len(posts_data),
        'data': posts_data
    })


@api_view(['POST'])
def create_external_post(request):
    """Create a post via external API."""
    title = request.data.get('title')
    body = request.data.get('body')
    user_id = request.data.get('userId', 1)
    
    if not title or not body:
        return Response(
            {'error': 'Title and body are required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    service = JSONPlaceholderService()
    result = service.create_post(title, body, user_id)
    
    if result is None:
        return Response(
            {'error': 'Failed to create post via external API'},
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )
    
    return Response({
        'success': True,
        'message': 'Post created successfully',
        'data': result
    }, status=status.HTTP_201_CREATED)
