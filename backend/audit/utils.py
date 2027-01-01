from .models import AuditLog

# Standard action names, so the log stays consistent.
LOGIN = 'LOGIN'
VIEW_SUBMITTER_DETAILS = 'VIEW_SUBMITTER_DETAILS'
UPDATE_STATUS = 'UPDATE_STATUS'
ADD_RESPONSE = 'ADD_RESPONSE'
FLAG_MISROUTED = 'FLAG_MISROUTED'
REASSIGN_FEEDBACK = 'REASSIGN_FEEDBACK'
EXPORT_REPORT = 'EXPORT_REPORT'
MANAGE_ACCOUNT = 'MANAGE_ACCOUNT'
MANAGE_DEPARTMENT = 'MANAGE_DEPARTMENT'


def record(user, action, target=''):
    """Write one audit entry. Example: record(request.user, VIEW_SUBMITTER_DETAILS, feedback.id)"""
    AuditLog.objects.create(user=user, action=action, target=str(target))