from django.contrib import admin

from .models import Feedback, StatusUpdate


class StatusUpdateInline(admin.TabularInline):
    model = StatusUpdate
    extra = 0


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = (
        "reference_number", "feedback_type", "submitter_category", "department",
        "is_anonymous", "status", "flagged_misrouted", "created_at",
    )
    list_filter = (
        "feedback_type", "submitter_category", "department", "status",
        "is_anonymous", "flagged_misrouted",
    )
    search_fields = ("reference_number", "message")
    readonly_fields = ("reference_number", "created_at", "updated_at")
    inlines = [StatusUpdateInline]

    def get_readonly_fields(self, request, obj=None):
        fields = super().get_readonly_fields(request, obj)
        # The anonymous/identified choice is fixed once feedback exists.
        return fields + ("is_anonymous",) if obj else fields