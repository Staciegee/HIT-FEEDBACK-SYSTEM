from django.conf import settings
from django.db import models


class AuditLog(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, null=True, blank=True,
        on_delete=models.SET_NULL, related_name='audit_entries',
    )
    action = models.CharField(max_length=50)
    target = models.CharField(max_length=255, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']
        indexes = [models.Index(fields=['action', 'timestamp'])]

    def __str__(self):
        return f'{self.timestamp:%Y-%m-%d %H:%M} {self.action}'