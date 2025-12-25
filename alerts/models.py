from django.db import models
from events.models import Event

class Alert(models.Model):
    STATUS_CHOICES = (
        ('OPEN', 'Open'),
        ('ACK', 'Acknowledged'),
        ('RESOLVED', 'Resolved'),
    )

    event = models.OneToOneField(
        Event,
        on_delete=models.CASCADE,
        related_name='alert'   # ✅ REQUIRED
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Alert {self.id} - {self.status}"