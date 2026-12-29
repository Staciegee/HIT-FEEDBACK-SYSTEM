from rest_framework import serializers

from departments.models import Department
from .models import Feedback


class FeedbackCreateSerializer(serializers.ModelSerializer):
    """Serializer for public feedback submissions."""

    class Meta:
        model = Feedback
        fields = [
            "reference_number",
            "feedback_type",
            "submitter_category",
            "department",
            "message",
            "is_anonymous",
            "submitter_name",
            "submitter_email",
            "submitter_phone",
            "submitter_id_number",
        ]

        read_only_fields = ["reference_number"]

        extra_kwargs = {
            "feedback_type": {"write_only": True},
            "submitter_category": {"write_only": True},
            "department": {"write_only": True},
            "message": {"write_only": True},
            "is_anonymous": {"write_only": True},
            "submitter_name": {"write_only": True},
            "submitter_email": {"write_only": True},
            "submitter_phone": {"write_only": True},
            "submitter_id_number": {"write_only": True},
        }

        submitter_category = serializers.ChoiceField(
    choices=Feedback.Category.choices,
    required=True
)

    def validate_department(self, value):
        if not value.is_active:
            raise serializers.ValidationError(
                "This department is not currently accepting feedback."
            )
        return value

    def validate(self, attrs):
        is_anonymous = attrs.get("is_anonymous", True)

        name = attrs.get("submitter_name", "").strip()
        email = attrs.get("submitter_email", "").strip()
        phone = attrs.get("submitter_phone", "").strip()
        id_number = attrs.get("submitter_id_number", "").strip()

        if is_anonymous:
            if any([name, email, phone, id_number]):
                raise serializers.ValidationError(
                    "Anonymous feedback must not contain personal details."
                )
        else:
            if not name:
                raise serializers.ValidationError(
                    {
                        "submitter_name":
                        "Your name is required for identified feedback."
                    }
                )

            if not email and not phone:
                raise serializers.ValidationError(
                    "Provide an email address or phone number."
                )

        return attrs