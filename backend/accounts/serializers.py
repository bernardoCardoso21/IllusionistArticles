from rest_framework import serializers

from .models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "username", "bio", "role"]
        read_only_fields = ["id", "role"]


class AuthorSerializer(serializers.ModelSerializer):
    """Minimal author representation for article listings."""

    class Meta:
        model = User
        fields = ["id", "username", "bio"]
