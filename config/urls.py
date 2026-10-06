from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('', include('company.urls')),
    path('', include('products.urls')),
    path('', include('manufacturing.urls')),
    path('', include('quality.urls')),
    path('', include('customers.urls')),
    path('', include('facilities.urls')),
    path('', include('careers.urls')),
    path('', include('enquiries.urls')),
    path('', include('custom_admin.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
