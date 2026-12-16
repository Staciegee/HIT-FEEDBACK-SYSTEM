import logging

from django.conf import settings
from django.core.mail import send_mail

logger = logging.getLogger(__name__)


def _send(to_email, subject, body):
    try:
        send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [to_email], fail_silently=False)
        return True
    except Exception:
        # A failed email must never break a submission or a response.
        logger.exception('Could not send email to %s', to_email)
        return False


def send_feedback_confirmation(feedback):
    """Confirmation for identified submissions. Anonymous ones have no address, so nothing is sent."""
    if feedback.is_anonymous or not feedback.submitter_email:
        return False
    subject = f'HIT Feedback received ({feedback.reference_number})'
    body = (
        f'Dear {feedback.submitter_name},\n\n'
        f'Thank you. Your {feedback.get_feedback_type_display().lower()} for '
        f'{feedback.department.name} has been received.\n'
        f'Your reference number is {feedback.reference_number}.\n\n'
        'Harare Institute of Technology'
    )
    return _send(feedback.submitter_email, subject, body)


def send_response_notification(feedback, message):
    """Email the official response to an identified submitter."""
    if feedback.is_anonymous or not feedback.submitter_email:
        return False
    subject = f'Response to your feedback ({feedback.reference_number})'
    body = (
        f'Dear {feedback.submitter_name},\n\n'
        f'{feedback.department.name} has responded to your feedback:\n\n'
        f'{message}\n\n'
        'Harare Institute of Technology'
    )
    return _send(feedback.submitter_email, subject, body)