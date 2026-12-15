from django.contrib import admin

from .models import Department, Feedback, StatusUpdate


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active")
    prepopulated_fields = {"slug": ("name",)}


class StatusUpdateInline(admin.TabularInline):
    model = StatusUpdate
    extra = 0


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("reference_number", "feedback_type", "department", "is_anonymous", "status", "created_at")
    list_filter = ("feedback_type", "department", "status", "is_anonymous")
    search_fields = ("reference_number", "message")
    readonly_fields = ("reference_number", "created_at", "updated_at")
    inlines = [StatusUpdateInline]

    def get_readonly_fields(self, request, obj=None):
        fields = super().get_readonly_fields(request, obj)
        # The anonymous/identified choice is fixed once feedback exists.
        return fields + ("is_anonymous",) if obj else fields