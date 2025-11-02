"""
Serializers for External API data.
"""
from rest_framework import serializers
from .models import ExternalUser, ExternalPost


class ExternalUserSerializer(serializers.ModelSerializer):
    """Serializer for ExternalUser model."""
    post_count = serializers.SerializerMethodField()

    class Meta:
        model = ExternalUser
        fields = [
            'id', 'external_id', 'name', 'username', 'email',
            'phone', 'website', 'company_name', 'company_catchphrase',
            'address_street', 'address_city', 'address_zipcode',
            'post_count', 'synced_at', 'created_at'
        ]
        read_only_fields = ['synced_at', 'created_at']

    def get_post_count(self, obj):
        """Get count of posts for this user."""
        return obj.posts.count()


class ExternalPostSerializer(serializers.ModelSerializer):
    """Serializer for ExternalPost model."""
    user_name = serializers.CharField(source='user.name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = ExternalPost
        fields = [
            'id', 'external_id', 'user', 'user_name', 'user_email',
            'title', 'body', 'synced_at', 'created_at'
        ]
        read_only_fields = ['synced_at', 'created_at']


class ExternalAPIResponseSerializer(serializers.Serializer):
    """Serializer for external API responses."""
    success = serializers.BooleanField()
    message = serializers.CharField()
    data = serializers.JSONField(required=False)
    count = serializers.IntegerField(required=False)
