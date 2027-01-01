from django.urls import path
from .views import (
    feedback_summary,
    recurring_concerns,
    export_feedback_csv,
)

urlpatterns = [
    path("summary/", feedback_summary, name="feedback-summary"),
    path("recurring-concerns/", recurring_concerns, name="recurring-concerns"),
    path("export/csv/", export_feedback_csv, name="export-feedback-csv"),
]