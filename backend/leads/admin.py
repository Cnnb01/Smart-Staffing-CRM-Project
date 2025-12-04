from django.contrib import admin
from .models import Lead, Contact, Note

# what to be shown on Admin Dashboard
admin.site.register(Lead)
admin.site.register(Contact)
admin.site.register(Note)
