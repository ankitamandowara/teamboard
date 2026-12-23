from django.contrib.auth.models import User
from rest_framework import serializers

from .models import KBEntry


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(min_length=8, write_only=True, trim_whitespace=False)
    company_name = serializers.CharField(max_length=255)
    email = serializers.EmailField()

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already exists.")
        return value


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(trim_whitespace=False)


class SearchSerializer(serializers.Serializer):
    search = serializers.CharField(max_length=255)


class KBEntrySerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)  # the brief shows id as a string

    class Meta:
        model = KBEntry
        fields = ["id", "question", "answer", "category"]
