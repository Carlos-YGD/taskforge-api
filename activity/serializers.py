from rest_framework import serializers
from .models import Comment, Activity


class CommentSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = Comment
        fields = [
            "id",
            "task",
            "author",
            "author_username",
            "body",
            "edited_at",
            "created_at",
        ]
        read_only_fields = ["edited_at", "created_at"]


class ActivitySerializer(serializers.ModelSerializer):
    actor_username = serializers.CharField(source="actor.username", read_only=True)

    class Meta:
        model = Activity
        fields = [
            "id",
            "actor",
            "actor_username",
            "verb",
            "target_type",
            "target_id",
            "changes",
            "created_at",
        ]
        read_only_fields = ["verb", "target_type", "target_id", "changes", "created_at"]
