# events_app/views.py
from rest_framework import viewsets
from .models import Event, Speaker, Registration
from .serializers import EventSerializer, SpeakerSerializer, RegistrationSerializer

# ViewSet untuk Event: CRUD penuh tersedia di sini
class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all().order_by('-date_time')
    serializer_class = EventSerializer

# ViewSet untuk Speaker: CRUD penuh
class SpeakerViewSet(viewsets.ModelViewSet):
    queryset = Speaker.objects.all().order_by('last_name')
    serializer_class = SpeakerSerializer

# ViewSet untuk Registration: CRUD penuh
class RegistrationViewSet(viewsets.ModelViewSet):
    queryset = Registration.objects.all().order_by('-registration_date')
    serializer_class = RegistrationSerializer
