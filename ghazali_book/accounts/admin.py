from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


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