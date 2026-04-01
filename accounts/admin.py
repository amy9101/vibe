from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display  = ('username', 'nickname', 'email', 'role', 'is_staff', 'created_at')
    list_filter   = ('role', 'is_staff', 'is_active')
    search_fields = ('username', 'nickname', 'email')
    list_editable = ('role',)
    fieldsets = UserAdmin.fieldsets + (
        ('추가 정보', {'fields': ('role', 'nickname', 'profile_image', 'bio')}),
    )
