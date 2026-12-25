from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import University, User

# Superusers only until the admin is scoped per university.
admin.site.has_permission = lambda request: request.user.is_active and request.user.is_superuser


@admin.action(description="Verify selected users")
def verify(modeladmin, request, queryset):
    for user in queryset.exclude(pk=request.user.pk):
        user.review(request.user, User.Status.VERIFIED)


@admin.register(User)
class AccountAdmin(UserAdmin):
    list_display = ["username", "matric_no", "university", "role", "status"]
    list_filter = ["status", "role", "university"]
    actions = [verify]
    fieldsets = UserAdmin.fieldsets + (("UniConnect", {"fields": ["university", "role", "status", "matric_no"]}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("UniConnect", {"fields": ["email", "university"]}),)


admin.site.register(University)
