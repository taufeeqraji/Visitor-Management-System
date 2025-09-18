from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from _keenthemes.views import SystemView
from .import views

app_name = 'profiles'

urlpatterns = [
    path('profilelist/', views.UserProfileListView.as_view(template_name = 'profiles/home-profile.html'), name='profilelist'),
    path('profile-details/<int:pk>/', views.UserProfileDetailView.as_view(template_name = 'profiles/user-profile/detail-profile.html'), name='profile-details'),
    path('profile-view/<int:pk>/', views.UserProfileView.as_view(template_name = 'profiles/user-profile/detail-profile.html'), name='profile-view'),
    path('profile-edit/<int:pk>/', views.UserProfileUpdateView.as_view(template_name = 'profiles/user-profile/update-profile.html'), name='profile-edit'),
    path('profile-update/<int:pk>/', views.OnlyUserProfileUpdateView.as_view(template_name = 'profiles/user-profile/update-profile.html'), name='profile-update'),
    path('addprofile/', views.UserProfileCreateView.as_view(template_name = 'profiles/user-profile/add-profile-n.html'), name='add-profile'),

]