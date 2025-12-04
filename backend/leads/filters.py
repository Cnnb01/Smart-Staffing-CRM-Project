import django_filters
from .models import Lead

class LeadFilter(django_filters.FilterSet):
    # This filter allows case-insensitive text search on first_name and last_name.
    search = django_filters.CharFilter(
        method='filter_search',
        label="Search (Name)"
    )

    # Filtering by date range (e.g., leads created after a certain date)
    created_at__gte = django_filters.DateFilter(
        field_name='created_at',
        lookup_expr='gte',
        label='Created After (YYYY-MM-DD)'
    )

    class Meta:
        model = Lead
        fields = ['status', 'owner', 'created_at']

    # custom search method to handle multiple fields
    def filter_search(self, queryset, name, value):
        from django.db.models import Q
        return queryset.filter(
            Q(first_name__icontains=value) | Q(last_name__icontains=value)
        )
