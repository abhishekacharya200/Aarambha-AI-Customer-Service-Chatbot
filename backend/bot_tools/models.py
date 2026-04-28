from django.db import models
from core.base_models import BaseModel
from gateway.models import Session


class EscalationTicket(BaseModel):
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('assigned', 'Assigned'),
        ('resolved', 'Resolved'),
    ]

    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='tickets')
    reason = models.TextField()
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='open')
    assigned_agent = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Ticket {self.id} [{self.status}]'
