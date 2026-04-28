from django.db import models
from core.base_models import BaseModel


class Session(BaseModel):
    PLATFORM_CHOICES = [
        ('web', 'Web'),
        ('telegram', 'Telegram'),
        ('whatsapp', 'WhatsApp'),
        ('api', 'API'),
    ]

    platform = models.CharField(max_length=32, choices=PLATFORM_CHOICES, default='web')
    external_user_id = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    metadata = models.JSONField(default=dict, blank=True)
    last_active = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['external_user_id', 'platform']),
            models.Index(fields=['last_active']),
        ]

    def __str__(self):
        return f'Session {self.id} [{self.platform}]'


class StoreOrder(models.Model):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    status = models.CharField(max_length=20)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)
    discount_total = models.DecimalField(max_digits=12, decimal_places=2)
    shipping_fee = models.DecimalField(max_digits=12, decimal_places=2)
    grand_total = models.DecimalField(max_digits=12, decimal_places=2)
    rejection_reason = models.TextField(blank=True, null=True)
    shipping_snapshot = models.JSONField(default=dict)
    user_id = models.BigIntegerField()

    class Meta:
        managed = False
        db_table = 'orders_order'


class StoreOrderStatusHistory(models.Model):
    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()
    status = models.CharField(max_length=20)
    note = models.TextField()
    actor_id = models.BigIntegerField(blank=True, null=True)
    order_id = models.BigIntegerField()

    class Meta:
        managed = False
        db_table = 'orders_orderstatushistory'
