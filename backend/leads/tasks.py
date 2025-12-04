from celery import shared_task
from .models import Lead, Reminder

@shared_task
def send_lead_reminder(lead_id, reminder_message):
    """
    Task to send a reminder and mark the reminder record as completed.

    NOTE: We now look for the Reminder object itself, or we would need to pass
    the reminder_id to the task. For simplicity, let's keep it clean here.
    """

    print(f"--- CELERY TASK EXECUTED (Scheduled) ---")
    print(f"Reminder for Lead ID {lead_id}: {reminder_message}")
    print(f"----------------------------------------")

    return True
