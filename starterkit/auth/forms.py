from django import forms
from .models import Role, Permission, UserRole, RolePermission

class RoleForm(forms.ModelForm):
    class Meta:
        model = Role
        fields = ['role_name', 'role_description', 'permissions']
        widgets = {
            'role_name': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'role_name', 'id': 'floatingInput1', 'placeholder': 'Enter Role Name'}),
            'role_description': forms.Textarea(attrs={'class': 'form-control form-control-solid', 'name': 'role_description', 'id': 'floatingInput1', 'placeholder': 'Enter Role Description'}),
            'permissions': forms.SelectMultiple(attrs={'class': 'form-select form-select-solid form-select-lg fw-semibol', 'name': 'permissions', 'data-control': 'select2', 'data-placeholder': 'Select Permissions', 'placeholder': 'Select Permissions'}),
        }

class PermissionForm(forms.ModelForm):
    class Meta:
        model = Permission
        fields = ['permission_name', 'codename', 'permission_description']
        widgets = {
            'permission_name': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'permission_name', 'id': 'floatingInput1', 'placeholder': 'Enter Permission Name'}),
            'codename': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'codename', 'id': 'floatingInput1', 'placeholder': 'Enter Codename'}),
            'permission_description': forms.Textarea(attrs={'class': 'form-control form-control-solid', 'name': 'permission_description', 'id': 'floatingInput1', 'placeholder': 'Enter Permission Description'}),
        }

class UserRoleForm(forms.ModelForm):
    class Meta:
        model = UserRole
        fields = ['user', 'role']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-select form-select-solid form-select-lg fw-semibol', 'name': 'user', 'data-control': 'select2', 'data-placeholder': 'Select User', 'placeholder': 'Select User'}),
            'role': forms.Select(attrs={'class': 'form-select form-select-solid form-select-lg fw-semibol', 'name': 'role', 'data-control': 'select2', 'data-placeholder': 'Select Role', 'placeholder': 'Select Role'}),
        }

class RolePermissionForm(forms.ModelForm):
    class Meta:
        model = RolePermission
        fields = ['role', 'permission']
        widgets = {
            'role': forms.Select(attrs={'class': 'form-select form-select-solid form-select-lg fw-semibol', 'name': 'role', 'data-control': 'select2', 'data-placeholder': 'Select Role', 'placeholder': 'Select Role'}),
            'permission': forms.Select(attrs={'class': 'form-select form-select-solid form-select-lg fw-semibol', 'name': 'permission', 'data-control': 'select2', 'data-placeholder': 'Select Permission', 'placeholder': 'Select Permission'}),
        }