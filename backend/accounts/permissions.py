from rest_framework.permissions import BasePermission

from .models import StaffUser

Role = StaffUser.Role


class _RolePermission(BasePermission):
    allowed_roles = ()

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.role in self.allowed_roles)


class IsDepartmentPersonnel(_RolePermission):
    allowed_roles = (Role.DEPARTMENT,)

    def has_permission(self, request, view):
        # Department personnel must also belong to a department.
        return super().has_permission(request, view) and request.user.department_id is not None


class IsManagement(_RolePermission):
    allowed_roles = (Role.MANAGEMENT,)


class IsAdmin(_RolePermission):
    allowed_roles = (Role.ADMIN,)


class IsManagementOrAdmin(_RolePermission):
    allowed_roles = (Role.MANAGEMENT, Role.ADMIN)