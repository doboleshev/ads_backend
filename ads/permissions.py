from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """Разрешение: только владелец или администратор могут редактировать/удалять"""
    
    def has_object_permission(self, request, view, obj):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Для записи - только владелец или админ
        return obj.author == request.user or request.user.is_admin


class IsCommentOwnerOrAdmin(permissions.BasePermission):
    """Разрешение для комментариев: только владелец или администратор"""
    
    def has_object_permission(self, request, view, obj):
        # Чтение разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Для записи - только владелец комментария или админ
        return obj.author == request.user or request.user.is_admin
