from django.contrib import admin
from .models import Project

    # This makes the Project model visible in the admin site
admin.site.register(Project)