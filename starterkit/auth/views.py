from typing import Any
from django.db.models.query import QuerySet
from _keenthemes.__init__ import KTLayout
from _keenthemes.libs.theme import KTTheme
from django.conf import settings
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Role, Permission, UserRole, RolePermission
from .forms import RoleForm, PermissionForm, UserRoleForm, RolePermissionForm

class RoleListView(ListView):
    model = Role
    template_name = 'roles/role-list.html'

class RoleCreateView(CreateView):
    model = Role
    form_class = RoleForm
    template_name = 'auth/roles/role-form.html'
    success_url = reverse_lazy('role-list')

class RoleUpdateView(UpdateView):
    model = Role
    form_class = RoleForm
    template_name = 'roles/role-form.html'
    success_url = reverse_lazy('role-list')

class RoleDeleteView(DeleteView):
    model = Role
    template_name = 'roles/role_confirm_delete.html'
    success_url = reverse_lazy('role-list')

class PermissionListView(ListView):
    model = Permission
    context_object_name = 'permissions'
    template_name = 'auth/permissions/permissions-list.html'

class PermissionCreateView(CreateView):
    model = Permission
    form_class = PermissionForm
    template_name = 'auth/permissions/permissions-form.html'
    success_url = reverse_lazy('permission-list')

class PermissionUpdateView(UpdateView):
    model = Permission
    form_class = PermissionForm
    template_name = 'auth/permissions/permissions-form.html'
    success_url = reverse_lazy('permission-list')

class PermissionDeleteView(DeleteView):
    model = Permission
    template_name = 'auth/permissions/permission-confirm-delete.html'
    success_url = reverse_lazy('permissions-list')

class UserRoleCreateView(CreateView):
    model = UserRole
    form_class = UserRoleForm
    template_name = 'auth/user-roles/user-role-form.html'
    success_url = reverse_lazy('user-role-list')

class RolePermissionCreateView(CreateView):
    model = RolePermission
    form_class = RolePermissionForm
    template_name = 'auth/user-roles/role-permission-form.html'
    success_url = reverse_lazy('role-permission-list')


class RoleListView(ListView):
    model = RolePermission
    template_name = 'auth/roles/role-description.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context


