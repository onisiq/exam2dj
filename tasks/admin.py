from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "is_done", "created_at", "completed_at")
    list_filter = ("is_done", "created_at", "completed_at")
    search_fields = ("title", "description")
