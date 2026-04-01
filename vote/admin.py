from django.contrib import admin
from .models import Poll, PollOption, PollVote


class PollOptionInline(admin.TabularInline):
    model = PollOption
    extra = 3


@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'is_multiple', 'is_active', 'end_date', 'created_at')
    list_filter = ('is_active', 'is_multiple')
    inlines = [PollOptionInline]


@admin.register(PollVote)
class PollVoteAdmin(admin.ModelAdmin):
    list_display = ('user', 'option', 'created_at')
