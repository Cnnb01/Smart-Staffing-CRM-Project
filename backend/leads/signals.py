from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.contenttypes.models import ContentType
from .models import AuditLog, Lead, Contact

old_instance_data = {}

@receiver(post_save, sender=Lead, dispatch_uid="audit_log_lead")
@receiver(post_save, sender=Contact, dispatch_uid="audit_log_contact")
def log_model_changes(sender, instance, created, **kwargs):
    request = kwargs.get('request', None)
    if not request or not request.user.is_authenticated:
        return

    user = request.user
    content_type = ContentType.objects.get_for_model(instance)
    if created:
        action = 'CREATED'
        changes = None
    else:
        action = 'UPDATED'
        old_data = old_instance_data.pop(instance.pk, None)
        changes = {}

        if old_data:
            #iterate over model's fields to find differences
            for field in instance._meta.fields:
                field_name = field.name
                current_value = getattr(instance, field_name)
                old_value = old_data.get(field_name)

                if field_name in ['id', 'created_at', 'timestamp']:
                    continue

                # compare values. Note: For complex fields (like foreign keys),
                # we compare the primary key or representation.
                if current_value != old_value:
                    changes[field_name] = {
                        'old': old_value,
                        'new': current_value
                    }

        if not changes:
            return # No meaningful change occurred, so don't log an audit trail

    AuditLog.objects.create(
        user=user,
        content_type=content_type,
        object_id=instance.pk,
        action=action,
        changes=changes
    )
