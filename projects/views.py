from rest_framework import viewsets, permissions
from .models import Project, Task
from .serializers import ProjectSerializer, TaskSerializer


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.select_related("team")
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.select_related("project", "project__team")
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    # Optional quick filters via query params:
    # /api/tasks/?project=1&status=todo&priority=high
    def get_queryset(self):
        qs = super().get_queryset()
        project = self.request.query_params.get("project")
        status = self.request.query_params.get("status")
        priority = self.request.query_params.get("priority")
        if project:
            qs = qs.filter(project_id=project)
        if status:
            qs = qs.filter(status=status)
        if priority:
            qs = qs.filter(priority=priority)
        return qs
