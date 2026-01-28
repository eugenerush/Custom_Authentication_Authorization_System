from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer, LoginSerializer, UserSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import IsAuthenticated
from .drf_permissions import HasAccess


# Регистрация
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()

        return Response(
            UserSerializer(user).data,
            status=status.HTTP_201_CREATED
        )

# Логин
class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']

        # Генерация JWT
        refresh = RefreshToken.for_user(user)
        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        })


# Профиль пользователя
class ProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


class DeleteUserView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request):
        user = request.user
        user.is_active = False  # мягкое удаление
        user.save()

        # Можно сразу "разлогинить" пользователя, удалив токен на клиенте
        return Response({"detail": "Пользователь деактивирован"}, status=status.HTTP_200_OK)


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        # На клиенте просто удаляем access/refresh токены
        return Response({"detail": "Вы вышли из системы"}, status=status.HTTP_200_OK)


class ObjectListView(APIView):
    permission_classes = [IsAuthenticated, HasAccess]
    action_name = 'read'
    resource_name = 'objects'

    def get(self, request):
        return Response([
            {"id": 1, "name": "Object A"},
            {"id": 2, "name": "Object B"},
        ])


class ObjectCreateView(APIView):
    permission_classes = [IsAuthenticated, HasAccess]
    action_name = 'write'
    resource_name = 'objects'

    def post(self, request):
        return Response({"detail": "Object created"})


class ObjectDeleteView(APIView):
    permission_classes = [IsAuthenticated, HasAccess]
    action_name = 'delete'
    resource_name = 'objects'

    def delete(self, request, object_id):
        return Response({"detail": f"Object {object_id} deleted"})
