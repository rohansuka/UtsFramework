# events_app/models.py
from django.db import models

class Event(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    date_time = models.DateTimeField()
    location = models.CharField(max_length=255)
    capacity = models.IntegerField()

    def __str__(self):
        return self.title

class Speaker(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    bio = models.TextField()
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Registration(models.Model):
    # Foreign Key ke Event
    event = models.ForeignKey(Event, related_name='registrations', on_delete=models.CASCADE)
    
    attendee_email = models.EmailField() # Email peserta
    registration_date = models.DateTimeField(auto_now_add=True)
    
    STATUS_CHOICES = [
        ('C', 'Confirmed'),
        ('W', 'Waiting List'),
        ('X', 'Cancelled'),
    ]
    status = models.CharField(max_length=1, choices=STATUS_CHOICES, default='C')

    def __str__(self):
        return f"{self.attendee_email} registered for {self.event.title}"

