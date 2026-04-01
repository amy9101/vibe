from django.contrib import admin
from .models import Notice


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'is_pinned', 'views', 'created_at')
    list_filter = ('is_pinned',)
    search_fields = ('title', 'content')
    list_editable = ('is_pinned',)
