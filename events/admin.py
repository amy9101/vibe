from django.contrib import admin
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_date', 'end_date', 'location', 'created_by', 'created_at')
    list_filter = ('start_date',)
    search_fields = ('title', 'description', 'location')
    date_hierarchy = 'start_date'
