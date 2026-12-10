"""Проверка права изменять собственные публикации и комментарии."""
from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAuthorOrReadOnly(BasePermission):
    """Разрешить чтение всем пользователям API, изменение — автору."""

    def has_object_permission(self, request, view, obj):
        """Проверить пользователя и тип запроса."""
        return request.method in SAFE_METHODS or obj.author == request.user
