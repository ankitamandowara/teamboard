from rest_framework.permissions import BasePermission

from .models import Company


class IsAdminUser(BasePermission):
    message = "Only platform admins can access this resource."

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        company = getattr(request.user, "company", None)
        return company is not None and company.role == Company.Role.ADMIN
