from rest_framework.permissions import BasePermission


class IsAdminOrEditor(BasePermission):
    """Allow access only to users with admin or editor role."""

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_admin_or_editor
        )


class IsAuthor(BasePermission):
    """Allow access only to the author of the object."""

    def has_object_permission(self, request, view, obj):
        return obj.author == request.user
