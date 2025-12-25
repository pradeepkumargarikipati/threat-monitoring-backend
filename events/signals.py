from django.db.models.signals import post_save
from django.dispatch import receiver
from events.models import Event
from alerts.models import Alert

@receiver(post_save, sender=Event)
def create_alert(sender, instance, created, **kwargs):
    if created and instance.severity in ['HIGH', 'CRITICAL']:
        Alert.objects.create(event=instance)