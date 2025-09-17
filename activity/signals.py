from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.forms.models import model_to_dict
from projects.models import Project, Task
from .models import Activity

User = get_user_model()
# Which fields to track for "updated" diffs
TASK_TRACKED_FIELDS = ["title", "status", "priority", "due_date", "description"]
PROJECT_TRACKED_FIELDS = ["name", "status", "description"]


def _compute_changes(instance, tracked_fields, before_dict):
    after_dict = model_to_dict(instance, fields=tracked_fields)
    changes = {}
    for f in tracked_fields:
        before = before_dict.get(f)
        after = after_dict.get(f)
        if before != after:
            changes[f] = [before, after]
    return changes or None


@receiver(post_save, sender=Task)
def on_task_save(sender, instance: Task, created, **kwargs):
    # Load "before" state from DB to compute a minimal diff on updates
    if created:
        Activity.objects.create(
            actor=None,  # actor can be added in views later; keeping None here
            verb=Activity.Verb.CREATED,
            target_type="task",
            target_id=instance.id,
            changes=None,
        )
    else:
        before = {}
        try:
            db_row = Task.objects.get(pk=instance.pk)
            before = model_to_dict(db_row, fields=TASK_TRACKED_FIELDS)
        except Task.DoesNotExist:
            pass
        changes = _compute_changes(instance, TASK_TRACKED_FIELDS, before)
        Activity.objects.create(
            actor=None,
            verb=Activity.Verb.UPDATED,
            target_type="task",
            target_id=instance.id,
            changes=changes,
        )


@receiver(post_save, sender=Project)
def on_project_save(sender, instance: Project, created, **kwargs):
    if created:
        Activity.objects.create(
            actor=None,
            verb=Activity.Verb.CREATED,
            target_type="project",
            target_id=instance.id,
            changes=None,
        )
    else:
        before = {}
        try:
            db_row = Project.objects.get(pk=instance.pk)
            before = model_to_dict(db_row, fields=PROJECT_TRACKED_FIELDS)
        except Project.DoesNotExist:
            pass
        changes = _compute_changes(instance, PROJECT_TRACKED_FIELDS, before)
        Activity.objects.create(
            actor=None,
            verb=Activity.Verb.UPDATED,
            target_type="project",
            target_id=instance.id,
            changes=changes,
        )
