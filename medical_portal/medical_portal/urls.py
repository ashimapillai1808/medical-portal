# medical_portal/urls.py
from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView  # Add this import
from django.contrib.auth.views import LogoutView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/login/')),  # Add this line
    path('', include('accounts.urls')),
    path('logout/', LogoutView.as_view(http_method_names=['get', 'post']), name='logout'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)