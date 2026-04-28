from django.db import models
from core.base_models import BaseModel
from gateway.models import Session


class ConversationLog(BaseModel):
    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='logs')
    intent = models.CharField(max_length=64, blank=True)
    tool_used = models.CharField(max_length=64, blank=True)
    escalated = models.BooleanField(default=False)
    latency_ms = models.IntegerField(null=True)
    success = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [models.Index(fields=['intent', 'created_at'])]
