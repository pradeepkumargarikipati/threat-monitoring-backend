from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Alert
from alerts.serializer import AlertSerializer
from .permissions import IsAdmin


class AlertViewSet(ModelViewSet):
    queryset = Alert.objects.select_related('event')
    serializer_class = AlertSerializer


def get_permissions(self):
    if self.action in ['update', 'partial_update']:
        return [IsAdmin()]
    return [IsAuthenticated()]