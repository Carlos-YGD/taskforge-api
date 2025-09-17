from django.contrib import admin
from .models import Comment, Activity


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("task", "author", "created_at", "edited_at")
    search_fields = ("body", "author__username", "task__title")
    list_filter = ("author",)


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ("verb", "target_type", "target_id", "actor", "created_at")
    list_filter = ("verb", "target_type")
    search_fields = ("actor__username",)
