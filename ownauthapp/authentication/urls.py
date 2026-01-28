from django.urls import path

from .admin_views import RoleListCreateView, AssignRoleView, RolePermissionView
from .views import RegisterView, LoginView, ProfileView, LogoutView, DeleteUserView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('delete/', DeleteUserView.as_view(), name='delete_user'),
    path('admin/roles/', RoleListCreateView.as_view()),
    path('admin/assign-role/', AssignRoleView.as_view()),
    path('admin/assign-permission/', RolePermissionView.as_view()),
]
