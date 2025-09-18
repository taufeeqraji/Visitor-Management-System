from django.urls import path
from django.conf import settings
from dashboards.views import DashboardsView
from .views import DashboardsView, VMSDashboardsView

app_name = 'dashboards'

urlpatterns = [
    path('', DashboardsView.as_view(template_name = 'pages/dashboards/index.html'), name='index'),

    path('vms-dashbaord/', VMSDashboardsView.as_view(template_name = 'dashboards/vms/dashboard.html'), name='vms-home'),

    path('error', DashboardsView.as_view(template_name = 'non-exist-file.html'), name='Error Page'),
]