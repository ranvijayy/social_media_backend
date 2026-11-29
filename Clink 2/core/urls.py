from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('interactions/', include('interactions.urls')),
    path('social/', include('social.urls')),
    path('notifications/', include('notifications.urls')),
    path('feed/', include('feed.urls')),
    path('', include('core.urls')),
]