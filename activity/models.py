from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinLengthValidator

User = get_user_model()


class Comment(models.Model):
    task = models.ForeignKey(
        "projects.Task", on_delete=models.CASCADE, related_name="comments"
    )
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    body = models.TextField(validators=[MinLengthValidator(1)])
    edited_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(
                fields=["task", "-created_at"], name="ix_comment_task_created"
            ),
        ]

    def __str__(self) -> str:
        return f"Comment by {self.author} on Task #{self.task_id}"


class Activity(models.Model):
    class Verb(models.TextChoices):
        CREATED = "created", "Created"
        UPDATED = "updated", "Updated"

    actor = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="activities",
    )
    verb = models.CharField(max_length=20, choices=Verb.choices)
    target_type = models.CharField(
        max_length=32
    )  # "task" | "project" (extend later if needed)
    target_id = models.PositiveIntegerField()
    changes = models.JSONField(
        null=True, blank=True
    )  # {"status": ["todo","done"], "title": ["Old","New"], ...}
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(
                fields=["target_type", "target_id", "-created_at"],
                name="ix_activity_target",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.actor} {self.verb} {self.target_type}#{self.target_id}"
