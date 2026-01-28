from django.test import TestCase
from ..models import User, Role, Permission, UserRole, RolePermission
from ..permissions import user_has_permission


class PermissionLogicTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            first_name='John',
            last_name='Doe',
            email='user@test.com',
            password='123456'
        )

    def test_user_without_permissions(self):
        self.assertFalse(
            user_has_permission(self.user, 'read', 'project')
        )

    def test_user_with_permission(self):
        role = Role.objects.create(name='reader')
        permission = Permission.objects.create(
            action='read',
            resource='project'
        )

        UserRole.objects.create(user=self.user, role=role)
        RolePermission.objects.create(role=role, permission=permission)

        self.assertTrue(
            user_has_permission(self.user, 'read', 'project')
        )

    def test_admin_permission_any_any(self):
        admin_role = Role.objects.create(name='admin')
        admin_permission = Permission.objects.create(
            action='any',
            resource='any'
        )

        UserRole.objects.create(user=self.user, role=admin_role)
        RolePermission.objects.create(
            role=admin_role,
            permission=admin_permission
        )

        self.assertTrue(
            user_has_permission(self.user, 'delete', 'invoice')
        )
        self.assertTrue(
            user_has_permission(self.user, 'update', 'user')
        )
