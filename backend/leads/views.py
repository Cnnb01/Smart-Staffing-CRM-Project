from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Lead, Contact, Note, Correspondence, Reminder, AuditLog
from .serializers import LeadSerializer, ContactSerializer, NoteSerializer, CorrespondenceSerializer, ReminderSerializer, AuditLogSerializer
from .permissions import IsManagerOrReadOnly  # <--- Import the new rule
from .tasks import send_lead_reminder
from .filters import LeadFilter

class LeadViewSet(viewsets.ModelViewSet):
    serializer_class = LeadSerializer
    permission_classes = [IsAuthenticated, IsManagerOrReadOnly]
    filterset_class = LeadFilter
    search_fields = ['first_name', 'last_name', 'status', 'owner__username']

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name='Manager').exists():
            return Lead.objects.all()
        return Lead.objects.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def perform_update(self, serializer):
        serializer.save(request=self.request)

class ContactViewSet(viewsets.ModelViewSet):
    serializer_class = ContactSerializer
    permission_classes = [IsAuthenticated, IsManagerOrReadOnly]
    queryset = Contact.objects.all()

    def perform_create(self, serializer):
        serializer.save(request=self.request)

    def perform_update(self, serializer):
        serializer.save(request=self.request)

class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated] # Anyone can delete their own notes? Up to you.
    queryset = Note.objects.all()

class CorrespondenceViewSet(viewsets.ModelViewSet):
    serializer_class = CorrespondenceSerializer
    permission_classes = [IsAuthenticated]
    queryset = Correspondence.objects.all()

    def perform_create(self, serializer):
        serializer.save(request=self.request) # Assuming user owns the log

class ReminderViewSet(viewsets.ModelViewSet):
    serializer_class = ReminderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name='Manager').exists():
            return Reminder.objects.all()
        return Reminder.objects.filter(lead__owner=user)

    def perform_create(self, serializer):
        # add Celery scheduling logic here
        instance = serializer.save()
        # schedule the Celery task
        # we use apply_async with the 'eta' (Estimated Time of Arrival)
        # set to the scheduled_time stored in the database.
        send_lead_reminder.apply_async(
            args=[instance.lead.id, instance.message],
            eta=instance.scheduled_time
        )

class AuditLogViewSet(viewsets.ReadOnlyModelViewSet): # Use ReadOnlyModelViewSet
    serializer_class = AuditLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Managers can see all logs, Agents see logs for their Leads.
        queryset = AuditLog.objects.all().order_by('-timestamp')
        user = self.request.user

        if user.groups.filter(name='Manager').exists():
            return queryset
        # get IDs of Leads owned by the current user
        owned_lead_ids = user.lead_set.values_list('id', flat=True)
        # filter AuditLog objects where content_type is 'Lead' AND object_id is in the owned IDs
        from django.contrib.contenttypes.models import ContentType
        lead_content_type = ContentType.objects.get_for_model(Lead)
        return queryset.filter(
            content_type=lead_content_type,
            object_id__in=owned_lead_ids
        )
