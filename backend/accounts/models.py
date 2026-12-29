from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models


class StaffUser(AbstractUser):
    class Role(models.TextChoices):
        DEPARTMENT = 'DEPARTMENT', 'Department personnel'
        MANAGEMENT = 'MANAGEMENT', 'University management'
        ADMIN = 'ADMIN', 'System administrator'

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.DEPARTMENT)
    department = models.ForeignKey(
        'departments.Department',
        null=True, blank=True,
        on_delete=models.PROTECT,
        related_name='staff',
    )

    def clean(self):
        super().clean()
        if self.role == self.Role.DEPARTMENT and not self.department:
            raise ValidationError({'department': 'Department personnel must belong to a department.'})

    def __str__(self):
        return f'{self.username} ({self.get_role_display()})'