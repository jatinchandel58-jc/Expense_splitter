from rest_framework import serializers
from .models import Group, GroupMember


class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = [
            "id", 
            "name",
            "created_by",
            "created_at",
            "updated_at"
        ]
        read_only_fields = ["created_by"]
        
    def create(self, validated_data):
        user = self.context["request"].user

        return Group.objects.create(
            created_by=user,
            **validated_data
        )