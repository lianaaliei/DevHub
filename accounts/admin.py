from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import Follow, User


class UserAdmin(BaseUserAdmin):
    list_display = ("username", "email", "is_email_verified", "is_active", "date_joined")
    fieldsets = BaseUserAdmin.fieldsets + (
        (
            "DevHub profile",
            {
                "fields": (
                    "is_email_verified",
                    "avatar",
                    "cover_image",
                    "bio",
                    "skills",
                    "tech_stack",
                    "website",
                    "github_url",
                    "linkedin_url",
                    "location",
                    "two_factor_enabled",
                )
            },
        ),
    )


admin.site.register(User, UserAdmin)
admin.site.register(Follow)
