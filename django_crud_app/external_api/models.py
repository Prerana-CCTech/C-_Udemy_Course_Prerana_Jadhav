"""
Models for storing external API data.
"""
from django.db import models


class ExternalUser(models.Model):
    """Model to store users fetched from external API."""
    external_id = models.IntegerField(unique=True)
    name = models.CharField(max_length=200)
    username = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    website = models.URLField(blank=True)
    company_name = models.CharField(max_length=200, blank=True)
    company_catchphrase = models.CharField(max_length=500, blank=True)
    address_street = models.CharField(max_length=200, blank=True)
    address_city = models.CharField(max_length=100, blank=True)
    address_zipcode = models.CharField(max_length=20, blank=True)
    synced_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['external_id']),
            models.Index(fields=['email']),
        ]

    def __str__(self):
        return f"{self.name} ({self.email})"


class ExternalPost(models.Model):
    """Model to store posts fetched from external API."""
    external_id = models.IntegerField(unique=True)
    user = models.ForeignKey(
        ExternalUser,
        on_delete=models.CASCADE,
        related_name='posts',
        null=True,
        blank=True
    )
    title = models.CharField(max_length=500)
    body = models.TextField()
    synced_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['external_id']),
        ]

    def __str__(self):
        return self.title[:50]
