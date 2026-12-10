from rest_framework.permissions import BasePermission

class EhAdmin(BasePermission):
    """
    Permissão personalizada para verificar se o usuário é um administrador.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.papel == 'ADMIN'