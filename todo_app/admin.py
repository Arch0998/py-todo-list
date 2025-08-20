from django.contrib import admin
from django.contrib.auth.admin import Group

from todo_app.models import Task, Tag


admin.site.unregister(Group)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = [
        "content",
        "created_at",
        "deadline",
        "is_done"
    ]
    list_filter = [
        "is_done",
        "created_at"
    ]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = [
        "name"
    ]
    search_fields = [
        "name"
    ]
