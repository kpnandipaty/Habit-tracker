from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('tracker.urls')),  # Changed from 'habit_tacker.urls'
    path('api-auth/', include('rest_framework.urls')),
    path('', RedirectView.as_view(url='api/', permanent=False)),
]
