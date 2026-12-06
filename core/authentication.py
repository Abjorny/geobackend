from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from .models import User
import uuid

class UUIDAuthentication(BaseAuthentication):
    def authenticate(self, request):
        user_id = request.headers.get('X-User-ID')
        if not user_id:
            return None

        try:
            uid = uuid.UUID(user_id)
            user = User.objects.get(id=uid)
            return (user, None)
        except (ValueError, User.DoesNotExist):
            raise AuthenticationFailed('Invalid user ID')