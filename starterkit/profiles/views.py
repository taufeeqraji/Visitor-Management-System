from typing import Any
from django.db.models.query import QuerySet
from django.core.exceptions import ObjectDoesNotExist
from _keenthemes.__init__ import KTLayout
from _keenthemes.libs.theme import KTTheme
from django.conf import settings
from django.db.models.base import Model as Model
from django.db.models.query import QuerySet
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from .models import UserProfile
from.forms import UserProfileForm, UserForm
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
# from django.views.generic.edit import UpdateView

# Create your views here.

class UserProfileListView(ListView):
    model = UserProfile
    template_name = 'profiles/home-profile.html'
    context_object_name = 'profile_list'
    permission_code = 'profile-view'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)

        # Add user details to the context
        KTTheme.addVendor('datatables')
        KTTheme.addJavascriptFile('js/custom/profiles/profiles-datatable.js')

        return context

class UserProfileDetailView(DetailView):
    model = UserProfile
    template_name = 'profiles/user-profile/detail-profile.html'
    context_object_name = 'profile'
    permission_code = 'profile-details'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)

        user = self.object.username
        context['user'] = user

        return context

class UserProfileView(LoginRequiredMixin, DetailView):
    model = UserProfile
    template_name = 'profiles/user-profile/detail-profile.html'
    context_object_name = 'profile'
    permission_code = 'profile-details'

    def profile_view(request):
        user_profile = get_object_or_404(UserProfile, username=request.user)
        return render(request, 'profiles/user-profile/detail-profile.html', {'profile': user_profile})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        user = self.object.username
        context['user'] = user
        return context

class OnlyUserProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = UserProfile
    template_name = 'profiles/user-profile/update-profile.html'
    form_class = UserProfileForm
    permission_code = 'user-profile-update'

    def get_object(self, queryset=None):
        return get_object_or_404(UserProfile, username=self.request.user)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context

class UserProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = UserProfile
    template_name = 'profiles/user-profile/update-profile.html'
    form_class = UserProfileForm
    permission_code = 'profile-update'

    def get_object(self, queryset=None):
        try:
            return UserProfile.objects.get(user=self.request.user)
        except ObjectDoesNotExist:
            # Create a new UserProfile if it does not exist
            return redirect('profiles:add-profile')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context = KTLayout.init(context)
        return context


class UserProfileCreateView(CreateView):
    permission_code = 'profile-add'

    def get(self, request):
        user_form = UserForm()
        profile_form = UserProfileForm()
        return render(request, 'profiles/user-profile/add-profile-n.html', {'user_form': user_form, 'profile_form': profile_form})

    def post(self, request):
        user_form = UserForm(request.POST)
        profile_form = UserProfileForm(request.POST, request.FILES)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()
            profile = profile_form.save(commit=False)
            profile.username = user
            profile.save()
            profile_form.save_m2m()  # Save many-to-many relationships
            return redirect('profiles:profilelist')  # Replace with your success URL
        return render(request, 'profiles/user-profile/add-profile-n.html', {'user_form': user_form, 'profile_form': profile_form})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # A function to init the global layout. It is defined in _keenthemes/__init__.py file
        context = KTLayout.init(context)
        return context

