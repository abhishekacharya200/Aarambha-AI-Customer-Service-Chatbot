from django.db import models
from core.base_models import BaseModel
from gateway.models import Session


class Message(BaseModel):
    ROLE_CHOICES = [
        ('user', 'User'),
        ('assistant', 'Assistant'),
        ('tool', 'Tool'),
    ]

    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='messages')
    role = models.CharField(max_length=16, choices=ROLE_CHOICES)
    content = models.TextField()
    intent = models.CharField(max_length=64, blank=True)
    entities = models.JSONField(default=dict, blank=True)
    tool_calls = models.JSONField(default=list, blank=True)
    latency_ms = models.IntegerField(null=True, blank=True)

    class Meta:
        ordering = ['created_at']
        indexes = [
            models.Index(fields=['session', 'created_at']),
        ]

    def __str__(self):
        return f'[{self.role}] {self.content[:60]}'
