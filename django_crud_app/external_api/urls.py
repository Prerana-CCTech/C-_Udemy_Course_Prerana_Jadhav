"""
URL routing for External API integration.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ExternalUserViewSet,
    ExternalPostViewSet,
    fetch_external_users,
    fetch_external_posts,
    create_external_post
)

router = DefaultRouter()
router.register(r'users', ExternalUserViewSet, basename='external-user')
router.register(r'posts', ExternalPostViewSet, basename='external-post')

urlpatterns = [
    path('', include(router.urls)),
    path('fetch/users/', fetch_external_users, name='fetch-external-users'),
    path('fetch/posts/', fetch_external_posts, name='fetch-external-posts'),
    path('create/post/', create_external_post, name='create-external-post'),
]
