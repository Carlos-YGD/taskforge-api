from rest_framework import serializers
from .models import Team, Membership


class MembershipReadSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source="user.id", read_only=True)
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Membership
        fields = ["user_id", "username", "role", "joined_at"]


class TeamSerializer(serializers.ModelSerializer):
    # Expose memberships (read-only) nested in the team payload
    members = MembershipReadSerializer(source="memberships", many=True, read_only=True)

    class Meta:
        model = Team
        fields = ["id", "name", "created_at", "members"]


class MembershipWriteSerializer(serializers.ModelSerializer):
    """
    Simple write path for adding/updating a user's membership.
    Expect: team, user, role. (joined_at is automatic)
    """

    class Meta:
        model = Membership
        fields = ["id", "team", "user", "role"]
