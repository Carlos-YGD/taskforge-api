from rest_framework import viewsets, permissions, mixins
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Comment, Activity
from .serializers import CommentSerializer, ActivitySerializer


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.select_related("task", "author").all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class ActivityViewSet(
    mixins.ListModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet
):
    """
    Read-only: list + retrieve. Filter list using:
    /api/activity/?target_type=task&target_id=1
    """

    queryset = Activity.objects.select_related("actor").all()
    serializer_class = ActivitySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = super().get_queryset()
        ttype = self.request.query_params.get("target_type")
        tid = self.request.query_params.get("target_id")
        if ttype:
            qs = qs.filter(target_type=ttype)
        if tid:
            qs = qs.filter(target_id=tid)
        return qs
