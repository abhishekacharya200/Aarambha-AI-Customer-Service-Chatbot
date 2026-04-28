from rest_framework import serializers
from .models import Session


class ChatRequestSerializer(serializers.Serializer):
    session_id = serializers.UUIDField(required=False, allow_null=True)
    platform = serializers.ChoiceField(
        choices=['web', 'telegram', 'whatsapp', 'api'],
        default='web'
    )
    message = serializers.CharField(max_length=2000)
    user_id = serializers.CharField(max_length=255, required=False, default='anonymous')


class ChatResponseSerializer(serializers.Serializer):
    session_id = serializers.UUIDField()
    reply = serializers.CharField()
    intent = serializers.CharField()
    entities = serializers.DictField()
    tool_calls = serializers.ListField()
    escalated = serializers.BooleanField()
    latency_ms = serializers.IntegerField()


class SessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Session
        fields = ['id', 'platform', 'external_user_id', 'is_active',
                  'metadata', 'created_at', 'last_active']
        read_only_fields = ['id', 'created_at', 'last_active']
