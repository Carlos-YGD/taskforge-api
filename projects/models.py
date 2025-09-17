from django.db import models
from django.db.models import Q
from teams.models import Team


class Project(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        COMPLETED = "completed", "Completed"
        ARCHIVED = "archived", "Archived"

    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name="projects")
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE,
        db_index=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["team", "status"], name="ix_project_team_status"),
            # Partial index sólo para proyectos activos (usar literal, no Project.Status.ACTIVE)
            models.Index(
                name="ix_project_team_active_only",
                fields=["team", "name"],
                condition=Q(status="active"),
            ),
        ]
        constraints = [
            # Unicidad condicional: (team, name) único sólo cuando el proyecto está activo
            models.UniqueConstraint(
                fields=["team", "name"],
                condition=Q(status="active"),
                name="uq_project_team_name_active_only",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.team.name})"


class Task(models.Model):
    class Status(models.TextChoices):
        TODO = "todo", "To Do"
        IN_PROGRESS = "in_progress", "In Progress"
        DONE = "done", "Done"

    class Priority(models.TextChoices):
        LOW = "low", "Low"
        MEDIUM = "medium", "Medium"
        HIGH = "high", "High"
        CRITICAL = "critical", "Critical"

    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.TODO,
        db_index=True,
    )
    priority = models.CharField(
        max_length=20,
        choices=Priority.choices,
        default=Priority.MEDIUM,
        db_index=True,
    )
    due_date = models.DateField(null=True, blank=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["status", "priority", "due_date", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["project", "title"],
                name="uq_task_project_title",
            ),
        ]
        indexes = [
            models.Index(fields=["project", "status"], name="ix_task_project_status"),
            models.Index(
                fields=["project", "priority"], name="ix_task_project_priority"
            ),
            models.Index(fields=["due_date"], name="ix_task_due_date"),
            # Partial index para tareas abiertas (usar literales en la condición)
            models.Index(
                name="ix_task_open_due",
                fields=["project", "due_date", "priority"],
                condition=Q(status__in=["todo", "in_progress"]),
            ),
        ]

    def __str__(self) -> str:
        return f"[{self.status}] {self.title}"
