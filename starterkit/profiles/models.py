from django.db import models
from django.contrib.auth.models import User
from django.core.files.storage import default_storage
from cms.models import ProfileStatus, CompanyName, DepartmentName, GenderType
from auth.models import Role

class UserProfile(models.Model):
    username = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_status = models.ForeignKey(ProfileStatus,on_delete=models.SET_NULL, null=True)
    user_fullname = models.CharField(max_length=50)
    user_id = models.CharField(unique=True, max_length=10, null=True, blank=True)
    company_id = models.CharField(max_length=10, null=True, blank=True)
    company_name = models.ForeignKey(CompanyName, on_delete=models.CASCADE, null=True, blank=True)
    department_name = models.ForeignKey(DepartmentName, on_delete=models.CASCADE, null=True, blank=True)
    user_title = models.CharField(max_length=50, null=True, blank=True)
    user_email = models.EmailField(null=True, blank=True)
    user_contact = models.CharField(max_length=15, null=True, blank=True)
    emergency_contact = models.CharField(max_length=15, null=True, blank=True)
    gender = models.ForeignKey(GenderType, on_delete=models.SET_NULL, null=True)
    ssmc_joining_date = models.DateField(null=True, blank=True)
    user_photo = models.ImageField(default='staff.png', upload_to='profiles/data/user-photos')
    user_role = models.ManyToManyField(Role, related_name='user_role')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username.username

    def delete(self, *args, **kwargs):
        if self.staff_photo and self.staff_photo.name != 'staff.png':
            if default_storage.exists(self.staff_photo.name):
                default_storage.delete(self.staff_photo.name)
        super().delete(*args, **kwargs)