from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, PhoneOTP


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    ordering = ("phone",)

    list_display = (
        "phone",
        "first_name",
        "last_name",
        "is_staff",
        "is_active",
    )

    search_fields = (
        "phone",
        "first_name",
        "last_name",
    )

    fieldsets = (
        (None, {
            "fields": ("phone", "password")
        }),
        ("Personal Information", {
            "fields": ("first_name", "last_name", "email")
        }),
        ("Permissions", {
            "fields": (
                "is_active",
                "is_staff",
                "is_superuser",
                "groups",
                "user_permissions",
            )
        }),
        ("Important Dates", {
            "fields": ("last_login", "date_joined")
        }),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "phone",
                "password1",
                "password2",
                "is_staff",
                "is_superuser",
                "is_active",
            ),
        }),
    )

@admin.register(PhoneOTP)
class PhoneOTPAdmin(admin.ModelAdmin):

    list_display = (
        "phone",
        "created_at",
        "expires_at",
        "attempts",
        "is_used",
    )

    search_fields = ("phone",)

    list_filter = ("is_used", "created_at")

    readonly_fields = (
        "phone",
        "code_hash",
        "created_at",
        "expires_at",
        "attempts",
        "is_used",
    )

    ordering = ("-created_at",)

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False