from rest_framework import serializers
from .models import Lead, Contact, Note, Correspondence, Reminder, AuditLog
from django.db.models import signals

class CorrespondenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Correspondence
        fields = '__all__'
    def create(self, validated_data):
        # extract the 'request' object (for the Audit Log signal)
        request = validated_data.pop('request', None)
        # safely create the instance using only model fields
        instance = Correspondence.objects.create(**validated_data)
        #manually send the signal (to ensure AuditLog records the creation)
        if request:
            signals.post_save.send(
                sender=Correspondence,
                instance=instance,
                created=True,
                request=request
            )
        return instance
class ContactSerializer(serializers.ModelSerializer):
    #fetches the logs for this specific contact
    correspondence = CorrespondenceSerializer(many=True, read_only=True)
    class Meta:
        model = Contact
        fields = '__all__'

    def create(self, validated_data):
        request = validated_data.pop('request', None)
        instance = Contact.objects.create(**validated_data)
        if request:
            signals.post_save.send(
                sender=Contact,
                instance=instance,
                created=True,
                request=request
            )
        return instance
class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = '__all__'

class LeadSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')
    contacts = ContactSerializer(many=True, read_only=True)
    notes = NoteSerializer(many=True, read_only=True)
    class Meta:
        model = Lead
        fields = '__all__'

    def create(self, validated_data):
        request = validated_data.pop('request', None)
        instance = Lead.objects.create(**validated_data)
        if request:
            signals.post_save.send(
                sender=Lead,
                instance=instance,
                created=True,
                request=request
            )
        return instance

class ReminderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reminder
        fields = '__all__'

class AuditLogSerializer(serializers.ModelSerializer):
    # display the username instead of the user ID
    user = serializers.ReadOnlyField(source='user.username')
    #custom field to display the type of object changed (Lead or Contact)
    content_object_type = serializers.SerializerMethodField()
    class Meta:
        model = AuditLog
        fields = ['id', 'user', 'timestamp', 'action', 'changes',
                  'object_id', 'content_object_type']
        read_only_fields = fields
    def get_content_object_type(self, obj):
        if obj.content_type:
            return obj.content_type.model.capitalize()
        return None
