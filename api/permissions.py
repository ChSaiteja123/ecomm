"""
api/permissions.py
Custom DRF permission classes.
"""
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsOwnerOrAdmin(BasePermission):
    """Allow access only to the object's owner or an admin user."""

    def has_object_permission(self, request, view, obj):
        if request.user and request.user.is_staff:
            return True
        # obj is an Order; check the user field
        return obj.user == request.user


class IsAdminOrReadOnly(BasePermission):
    """
    Read access for everyone.
    Write access only for admin/staff users.
    """

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user and request.user.is_staff
