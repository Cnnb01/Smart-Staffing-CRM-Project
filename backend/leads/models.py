from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
# Create your models here.

class Lead(models.Model):
    STATUS_CHOICES = [('NEW', 'New'), ('CONTACTED', 'Contacted'), ('CLOSED', 'Closed')]
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='NEW')
    owner = models.ForeignKey(User, on_delete=models.CASCADE) # Links to the Agent/Manager
    created_at = models.DateTimeField(auto_now_add=True)

class Contact(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name='contacts')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

class Note(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name='notes')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Correspondence(models.Model):
    TYPES = [('EMAIL', 'Email'), ('CALL', 'Phone Call'), ('MEETING', 'Meeting')]
    contact = models.ForeignKey(Contact, on_delete=models.CASCADE, related_name='correspondence')
    date = models.DateTimeField(auto_now_add=True)
    type = models.CharField(max_length=20, choices=TYPES)
    details = models.TextField()

    def __str__(self):
        return f"{self.type} with {self.contact.name}"

class Reminder(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name='reminders')
    scheduled_time = models.DateTimeField()
    message = models.TextField()
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reminder for {self.lead.first_name} at {self.scheduled_time.strftime('%Y-%m-%d %H:%M')}"

class AuditLog(models.Model):
    # who made the change
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    # when the change happened
    timestamp = models.DateTimeField(auto_now_add=True)
    # what action was taken (e.g., 'UPDATED', 'CREATED', 'DELETED')
    action = models.CharField(max_length=10)
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
    changes = models.JSONField(blank=True, null=True)

    def __str__(self):
        return f"{self.user} {self.action} {self.content_object} on {self.timestamp.strftime('%Y-%m-%d %H:%M')}"
