from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # This line enables the built-in login/logout URLs
    path('accounts/', include('django.contrib.auth.urls')), 
    
    # This connects your 'tracker' app
    path('', include('tracker.urls')), 
]