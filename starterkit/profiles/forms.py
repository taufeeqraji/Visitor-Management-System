from django import forms
from django.contrib.auth.models import User
from .import models

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'password', 'first_name', 'last_name', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'fform-control form-control-solid mb-3 mb-lg-0', 'name': 'username',  'id': 'floatingInput1', 'placeholder': 'Enter Username'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control form-control-solid', 'type': 'password', 'name': 'password',  'id': 'floatingInput1', 'placeholder': 'Enter Password'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'first_name',  'id': 'floatingInput1', 'placeholder': 'Enter First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'last_name',  'id': 'floatingInput1', 'placeholder': 'Enter Last Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control form-control-solid', 'name': 'email',  'id': 'floatingInput1', 'placeholder': 'Enter Email'}),
        }


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = models.UserProfile
        fields = ['profile_status', 'user_fullname', 'user_id', 'user_role', 'company_id', 'company_name', 'department_name', 'user_title', 'user_email', 'user_contact', 'emergency_contact',
                  'gender', 'ssmc_joining_date', 'user_photo']
        widgets = {
            'profile_status': forms.Select(attrs={'class': 'form-select form-select-solid form-select-lg fw-semibol', 'name': 'profile_status', 'data-control': 'select2', 'data-placeholder': 'Select Profile Status', 'placeholder': 'Select Profile Status'}),
            'user_fullname': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'user_fullname',  'id': 'floatingInput1', 'placeholder': 'Enter Full Name'}),
            'user_id': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'user_id',  'id': 'floatingInput1', 'placeholder': 'Enter user ID'}),
            'company_id': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'company_id',  'id': 'floatingInput1', 'placeholder': 'Enter Company ID'}),
            'company_name': forms.Select(attrs={'class': 'form-select form-select-solid form-select-lg fw-semibol', 'name': 'company_name', 'data-control': 'select2', 'data-placeholder': 'Select Company Name', 'placeholder': 'Enter Company Name'}),
            'department_name': forms.Select(attrs={'class': 'form-select form-select-solid form-select-lg fw-semibol', 'name': 'department_name', 'data-control': 'select2', 'data-placeholder': 'Select Department Name', 'placeholder': 'Enter Department Name'}),
            'user_title': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'user_title',  'id': 'floatingInput1', 'placeholder': 'Enter user Title'}),
            'user_email': forms.EmailInput(attrs={'class': 'form-control form-control-solid', 'name': 'user_email',  'id': 'floatingInput1', 'placeholder': 'Enter Email'}),
            'user_contact': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'user_contact',  'id': 'floatingInput1', 'placeholder': 'Enter Contact'}),
            'emergency_contact': forms.TextInput(attrs={'class': 'form-control form-control-solid', 'name': 'emergency_contact',  'id': 'floatingInput1', 'placeholder': 'Enter Emergency Contact'}),
            'gender': forms.Select(attrs={'class': 'form-select form-select-solid form-select-lg fw-semibol', 'name': 'gender', 'data-control': 'select2', 'data-placeholder': 'Select gender', 'placeholder': 'Select gender'}),
            'user_nationality': forms.Select(attrs={'class': 'form-select form-select-solid form-select-lg fw-semibol', 'name': 'user_nationality', 'data-control': 'select2', 'data-placeholder': 'Select Nationality', 'placeholder': 'Select Nationality'}),
            'ssmc_joining_date': forms.TextInput(attrs={'class': 'form-control form-control-solid ps-12', 'name': 'ssmc_joining_date', 'id': 'ssmc_joining_date', 'placeholder': 'Select user SSMC joining dtae'}),

        }

