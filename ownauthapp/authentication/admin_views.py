from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .drf_permissions import IsAdmin
from .models import Role
from .models import User, UserRole
from .models import Permission, RolePermission


class RoleListCreateView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def get(self, request):
        roles = Role.objects.all()
        return Response([
            {"id": r.id, "name": r.name, "description": r.description}
            for r in roles
        ])

    def post(self, request):
        role = Role.objects.create(
            name=request.data['name'],
            description=request.data.get('description')
        )
        return Response(
            {"id": role.id, "name": role.name},
            status=201
        )


class AssignRoleView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def post(self, request):
        user = User.objects.get(id=request.data['user_id'])
        role = Role.objects.get(id=request.data['role_id'])

        UserRole.objects.get_or_create(
            user=user,
            role=role
        )

        return Response({"detail": "Role assigned"})


class RolePermissionView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def post(self, request):
        role = Role.objects.get(id=request.data['role_id'])
        permission = Permission.objects.get(id=request.data['permission_id'])

        RolePermission.objects.get_or_create(
            role=role,
            permission=permission
        )

        return Response({"detail": "Permission assigned to role"})
