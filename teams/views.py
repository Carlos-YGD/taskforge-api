from rest_framework import viewsets, permissions
from .models import Team, Membership
from .serializers import TeamSerializer, MembershipWriteSerializer


class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all().prefetch_related("memberships__user")
    serializer_class = TeamSerializer
    permission_classes = [permissions.IsAuthenticated]


class MembershipViewSet(viewsets.ModelViewSet):
    queryset = Membership.objects.select_related("team", "user")
    serializer_class = MembershipWriteSerializer
    permission_classes = [permissions.IsAuthenticated]
