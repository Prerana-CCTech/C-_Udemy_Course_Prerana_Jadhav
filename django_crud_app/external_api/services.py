"""
Service layer for external API integration.
"""
import requests
from django.conf import settings
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)


class JSONPlaceholderService:
    """Service to interact with JSONPlaceholder API."""
    
    def __init__(self):
        self.base_url = settings.EXTERNAL_API_BASE_URL
        self.timeout = 10
    
    def _make_request(self, endpoint: str, method: str = 'GET', data: Optional[Dict] = None) -> Optional[Dict]:
        """Make HTTP request to external API."""
        url = f"{self.base_url}/{endpoint}"
        
        try:
            if method == 'GET':
                response = requests.get(url, timeout=self.timeout)
            elif method == 'POST':
                response = requests.post(url, json=data, timeout=self.timeout)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.RequestException as e:
            logger.error(f"Error making request to {url}: {str(e)}")
            return None
    
    def get_users(self, user_id: Optional[int] = None) -> Optional[List[Dict]]:
        """Fetch users from external API."""
        endpoint = f"users/{user_id}" if user_id else "users"
        result = self._make_request(endpoint)
        
        if result and user_id:
            return [result]
        return result
    
    def get_posts(self, post_id: Optional[int] = None, user_id: Optional[int] = None) -> Optional[List[Dict]]:
        """Fetch posts from external API."""
        if post_id:
            endpoint = f"posts/{post_id}"
        elif user_id:
            endpoint = f"users/{user_id}/posts"
        else:
            endpoint = "posts"
        
        result = self._make_request(endpoint)
        
        if result and post_id:
            return [result]
        return result
    
    def get_comments(self, post_id: int) -> Optional[List[Dict]]:
        """Fetch comments for a specific post."""
        endpoint = f"posts/{post_id}/comments"
        return self._make_request(endpoint)
    
    def create_post(self, title: str, body: str, user_id: int) -> Optional[Dict]:
        """Create a new post via external API."""
        data = {
            'title': title,
            'body': body,
            'userId': user_id
        }
        return self._make_request('posts', method='POST', data=data)
    
    def get_todos(self, user_id: Optional[int] = None) -> Optional[List[Dict]]:
        """Fetch todos from external API."""
        if user_id:
            endpoint = f"users/{user_id}/todos"
        else:
            endpoint = "todos"
        return self._make_request(endpoint)
