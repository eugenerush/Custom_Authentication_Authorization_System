from rest_framework.permissions import BasePermission
from .permissions import user_has_permission


class HasAccess(BasePermission):
    def has_permission(self, request, view):
        action = getattr(view, 'action_name', None)
        resource = getattr(view, 'resource_name', None)

        if not action or not resource:
            return False

        return user_has_permission(
            request.user,
            action=action,
            resource=resource
        )


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return user_has_permission(
            request.user,
            action='any',
            resource='any'
        )
