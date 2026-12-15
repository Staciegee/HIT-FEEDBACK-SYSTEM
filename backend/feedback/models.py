"""Data model for the HIT University-Wide Feedback Management System.

Design rules (from the agreed direction):
  * Anonymous feedback stores NO submitter identity; the submitter gets a
    reference number to track it.
  * Identified feedback stores voluntarily supplied details.
  * The anonymous/identified choice cannot change after submission.
"""
import secrets

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import IntegrityError, models, transaction
from django.db.models import Q

# No 0/O/1/I/L so reference numbers are easy to read out or type.
_REF_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"


def _generate_reference() -> str:
    """Random, unguessable reference like HIT-7KQ2-M9XW4D (~50 bits)."""
    part1 = "".join(secrets.choice(_REF_ALPHABET) for _ in range(4))
    part2 = "".join(secrets.choice(_REF_ALPHABET) for _ in range(6))
    return f"HIT-{part1}-{part2}"


class Department(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)
    is_active = models.BooleanField(
        default=True, help_text="Inactive departments are hidden from the submission form."
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Feedback(models.Model):
    class FeedbackType(models.TextChoices):
        COMPLIMENT = "compliment", "Compliment"
        COMPLAINT = "complaint", "Complaint"
        SUGGESTION = "suggestion", "Suggestion"

    class Status(models.TextChoices):
        NEW = "new", "New"
        UNDER_REVIEW = "under_review", "Under review"
        IN_PROGRESS = "in_progress", "In progress"
        RESOLVED = "resolved", "Resolved"
        CLOSED = "closed", "Closed"

    reference_number = models.CharField(
        max_length=20, unique=True, editable=False, db_index=True
    )
    feedback_type = models.CharField(max_length=20, choices=FeedbackType.choices)
    department = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name="feedback"
    )
    message = models.TextField(max_length=5000)

    # Fixed after creation (enforced in save()).
    is_anonymous = models.BooleanField(default=True)

    # Identity fields: must stay empty when is_anonymous is True.
    submitter_name = models.CharField(max_length=150, blank=True, default="")
    submitter_email = models.EmailField(blank=True, default="")
    submitter_phone = models.CharField(max_length=30, blank=True, default="")
    submitter_id_number = models.CharField(
        max_length=30, blank=True, default="",
        help_text="Student or staff number (optional).",
    )

    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.NEW, db_index=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    IDENTITY_FIELDS = (
        "submitter_name", "submitter_email", "submitter_phone", "submitter_id_number",
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "feedback"
        indexes = [models.Index(fields=["department", "status"])]
        constraints = [
            # Database-level backstop: anonymous rows can never hold identity data.
            models.CheckConstraint(
                name="anonymous_feedback_has_no_identity",
                condition=Q(is_anonymous=False)
                | (
                    Q(submitter_name="")
                    & Q(submitter_email="")
                    & Q(submitter_phone="")
                    & Q(submitter_id_number="")
                ),
            ),
            # Identified rows need a name and at least one way to reach them.
            models.CheckConstraint(
                name="identified_feedback_has_name_and_contact",
                condition=Q(is_anonymous=True)
                | (~Q(submitter_name="") & (~Q(submitter_email="") | ~Q(submitter_phone=""))),
            ),
        ]

    def __str__(self):
        return f"{self.reference_number} ({self.get_feedback_type_display()})"

    # ---- validation -------------------------------------------------------
    def clean(self):
        super().clean()
        errors = {}
        if self.is_anonymous:
            for field in self.IDENTITY_FIELDS:
                if getattr(self, field):
                    errors[field] = "Anonymous feedback must not include identity details."
        else:
            if not self.submitter_name.strip():
                errors["submitter_name"] = "Name is required for identified feedback."
            if not (self.submitter_email or self.submitter_phone):
                errors["submitter_email"] = "Provide an email address or phone number."
        if errors:
            raise ValidationError(errors)

    def save(self, *args, **kwargs):
        # Anonymity choice is immutable after submission.
        if self.pk:
            original = (
                Feedback.objects.filter(pk=self.pk)
                .values_list("is_anonymous", flat=True)
                .first()
            )
            if original is not None and original != self.is_anonymous:
                raise ValidationError("The anonymous/identified choice cannot be changed.")
            return super().save(*args, **kwargs)

        self.full_clean(exclude=["reference_number"])
        # Retry on the (very unlikely) reference-number collision.
        for _ in range(5):
            self.reference_number = _generate_reference()
            try:
                with transaction.atomic():
                    return super().save(*args, **kwargs)
            except IntegrityError:
                if not Feedback.objects.filter(
                    reference_number=self.reference_number
                ).exists():
                    raise  # a different integrity error, not a collision
        raise RuntimeError("Could not generate a unique reference number.")


class StatusUpdate(models.Model):
    """History of status changes and notes on a piece of feedback."""

    feedback = models.ForeignKey(
        Feedback, on_delete=models.CASCADE, related_name="updates"
    )
    status = models.CharField(max_length=20, choices=Feedback.Status.choices)
    note = models.TextField(blank=True)
    is_public = models.BooleanField(
        default=True,
        help_text="Public notes are visible to the submitter via the reference number.",
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.feedback.reference_number} -> {self.get_status_display()}"