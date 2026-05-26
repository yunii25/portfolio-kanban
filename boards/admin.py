from django.contrib import admin
from .models import Task

# This tells Django to show our Tasks table in the admin panel
admin.site.register(Task)