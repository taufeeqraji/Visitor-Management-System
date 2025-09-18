from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Permission(models.Model):
    permission_name = models.CharField(max_length=50, unique=True)
    codename = models.CharField(max_length=50, unique=True)
    permission_description = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.permission_name

class Role(models.Model):
    role_name = models.CharField(max_length=50, unique=True)
    role_description = models.TextField()
    permissions = models.ManyToManyField(Permission, related_name='roles')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.role_name

class RolePermission(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.role.role_name + ' - ' + self.permission.permission_name

class UserRole(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username + ' - ' + self.role.role_name

