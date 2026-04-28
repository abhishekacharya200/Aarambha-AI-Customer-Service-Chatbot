from rest_framework.permissions import BasePermission


class IsAPIKeyAuthenticated(BasePermission):
    """Allow access via API key in header for platform integrations."""

    def has_permission(self, request, view):
        from django.conf import settings
        api_key = request.headers.get('X-API-Key', '')
        allowed = getattr(settings, 'ALLOWED_API_KEYS', [])
        if allowed:
            return api_key in allowed
        return True  # Open in dev if no keys configured
