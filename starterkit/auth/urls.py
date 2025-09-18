from django.urls import path
from django.conf import settings
from auth.signin.views import AuthSigninView
from auth.signup.views import AuthSignupView
from auth.reset_password.views import AuthResetPasswordView
from auth.new_password.views import AuthNewPasswordView
from .import views
app_name = 'auth'

urlpatterns = [
    path('signin', AuthSigninView.as_view(template_name = 'pages/auth/signin.html'), name='signin'),
    path('signup', AuthSignupView.as_view(template_name = 'pages/auth/signup.html'), name='signup'),
    path('reset-password', AuthResetPasswordView.as_view(template_name = 'pages/auth/reset-password.html'), name='reset-password'),
    path('new-password', AuthNewPasswordView.as_view(template_name = 'pages/auth/new-password.html'), name='new-password'),

    path('roles/', views.RoleListView.as_view(), name='role-list'),
    path('roles/add/', views.RoleCreateView.as_view(), name='role-add'),
    path('roles/<int:pk>/edit/', views.RoleUpdateView.as_view(), name='role-edit'),
    path('roles/<int:pk>/delete/', views.RoleDeleteView.as_view(), name='role-delete'),

    path('permissions/', views.PermissionListView.as_view(), name='permissions-list'),
    path('permissions/add/', views.PermissionCreateView.as_view(), name='permissions-add'),
    path('permissions/<int:pk>/edit/', views.PermissionUpdateView.as_view(), name='permissions-edit'),
    path('permissions/<int:pk>/delete/', views.PermissionDeleteView.as_view(), name='permissions-delete'),

    path('user-roles/add/', views.UserRoleCreateView.as_view(), name='user-role-add'),
    path('role-permissions/add/', views.RolePermissionCreateView.as_view(), name='role-permissions-add'),
    path('rolelist', views.RoleListView.as_view(template_name = 'auth/roles/role-description.html'), name='rolelist'),
]