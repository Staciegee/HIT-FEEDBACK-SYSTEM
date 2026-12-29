
from django.test import TestCase
from django.core.exceptions import ValidationError

from .models import Department, Feedback


class FeedbackModelTests(TestCase):

    def setUp(self):
        self.department = Department.objects.create(
            name="Computer Science",
            slug="computer-science"
        )

    def test_anonymous_feedback_can_be_created(self):
        feedback = Feedback.objects.create(
            feedback_type=Feedback.FeedbackType.COMPLAINT,
            department=self.department,
            message="The laboratory computers need maintenance.",
            is_anonymous=True
        )

        self.assertTrue(feedback.is_anonymous)
        self.assertEqual(feedback.submitter_name, "")
        self.assertEqual(feedback.submitter_email, "")
        self.assertTrue(feedback.reference_number.startswith("HIT-"))

    def test_identified_feedback_can_be_created(self):
        feedback = Feedback.objects.create(
            feedback_type=Feedback.FeedbackType.SUGGESTION,
            department=self.department,
            message="Please improve internet connectivity.",
            is_anonymous=False,
            submitter_name="Test Student",
            submitter_email="student@example.com"
        )

        self.assertFalse(feedback.is_anonymous)
        self.assertEqual(feedback.submitter_name, "Test Student")
        self.assertEqual(feedback.submitter_email, "student@example.com")

    def test_anonymous_feedback_cannot_contain_identity_details(self):
        feedback = Feedback(
            feedback_type=Feedback.FeedbackType.COMPLAINT,
            department=self.department,
            message="Testing anonymous identity protection.",
            is_anonymous=True,
            submitter_name="Test Student"
        )

        with self.assertRaises(ValidationError):
            feedback.save()

    def test_identified_feedback_requires_name_and_contact(self):
        feedback = Feedback(
            feedback_type=Feedback.FeedbackType.COMPLAINT,
            department=self.department,
            message="Testing identified feedback validation.",
            is_anonymous=False
        )

        with self.assertRaises(ValidationError):
            feedback.save()

    def test_anonymity_choice_cannot_be_changed(self):
        feedback = Feedback.objects.create(
            feedback_type=Feedback.FeedbackType.COMPLAINT,
            department=self.department,
            message="Testing anonymity protection.",
            is_anonymous=True
        )

        feedback.is_anonymous = False
        feedback.submitter_name = "Test Student"
        feedback.submitter_email = "student@example.com"

        with self.assertRaises(ValidationError):
            feedback.save()
