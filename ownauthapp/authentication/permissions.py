from .models import RolePermission, UserRole
from django.db.models import Q


ANY = 'any'

def user_has_permission(user, action: str, resource: str) -> bool:
    if not user.is_authenticated or not user.is_active:
        return False

    role_ids = UserRole.objects.filter(
        user=user
    ).values_list('role_id', flat=True)

    return RolePermission.objects.filter(
        role_id__in=role_ids
    ).filter(
        Q(permission__action=action, permission__resource=resource) |
        Q(permission__action=action, permission__resource=ANY) |
        Q(permission__action=ANY, permission__resource=resource) |
        Q(permission__action=ANY, permission__resource=ANY)
    ).exists()
