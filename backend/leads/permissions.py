from rest_framework import permissions

class IsManagerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow Managers to delete.
    Agents can Create, Read, and Update their own leads
    , but NOT Delete them.
    """
    def has_permission(self, request, view):
        if request.method in ['GET', 'POST', 'PUT', 'PATCH', 'HEAD', 'OPTIONS']:
            return True

        # if deleting, check if they are in the 'Manager' group
        if request.method == 'DELETE':
            return request.user.groups.filter(name='Manager').exists()

        return False
