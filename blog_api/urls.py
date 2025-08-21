
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('blog.api_urls')),
    path('', include('blog.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
]
