
from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from _keenthemes.views import SystemView
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Dashboard urls
    path('dashboard/', include('dashboards.urls')),

    # Auth urls
    path('', include('auth.urls')),

    # CMS Urls
    path('cms/', include('cms.urls')),

    # Profiles Urls
    path('users/', include('profiles.urls')),

    # VMS urls
    path('vms/', include('vms.urls')),
] + static(settings.MEDIA_URL , document_root = settings.MEDIA_ROOT) + static(settings.STATIC_URL, document_root = settings.STATIC_ROOT)

handler404 = SystemView.as_view(template_name = 'pages/' + settings.KT_THEME + '/system/not-found.html', status=404)
handler500 = SystemView.as_view(template_name = 'pages/' + settings.KT_THEME + '/system/error.html', status=500)
