from rest_framework import serializers
from users.models import CustomUser
from .models import Project, Task

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ["email", "username", "first_name", "last_name", "role", "password"]

class ProjectSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.email")

    class Meta:
        model = Project
        fields = ["id", "title", "description", "owner", "created_at"]

class TaskSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.email")

    class Meta:
        model = Task
        fields = ["id", "title", "description", "status", "project", "owner", "created_at", "updated_at"]
