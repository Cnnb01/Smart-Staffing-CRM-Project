from celery import shared_task

@shared_task
def send_lead_reminder(lead_id, reminder_message):
    print(f"--- CELERY TASK EXECUTED (Scheduled) ---")
    print(f"Reminder for Lead ID {lead_id}: {reminder_message}")
    print(f"----------------------------------------")

    return True
