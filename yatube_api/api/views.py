"""Контроллеры API публикаций, групп и комментариев."""
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from posts.models import Group, Post

from .permissions import IsAuthorOrReadOnly
from .serializers import CommentSerializer, GroupSerializer, PostSerializer


class PostViewSet(viewsets.ModelViewSet):
    """Работа с публикациями авторизованных пользователей."""

    queryset = Post.objects.select_related('author', 'group').all()
    serializer_class = PostSerializer
    permission_classes = (IsAuthenticated, IsAuthorOrReadOnly)

    def perform_create(self, serializer):
        """Назначить автором пользователя, отправившего запрос."""
        serializer.save(author=self.request.user)


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """Просмотр списка групп и сведений об отдельной группе."""

    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    permission_classes = (IsAuthenticated,)


class CommentViewSet(viewsets.ModelViewSet):
    """Работа с комментариями к определённой публикации."""

    serializer_class = CommentSerializer
    permission_classes = (IsAuthenticated, IsAuthorOrReadOnly)

    def get_post(self):
        """Найти публикацию из URL или вернуть ошибку 404."""
        return get_object_or_404(Post, pk=self.kwargs['post_id'])

    def get_queryset(self):
        """Получить только комментарии указанной публикации."""
        return self.get_post().comments.select_related('author').all()

    def perform_create(self, serializer):
        """Привязать комментарий к автору запроса и публикации из URL."""
        serializer.save(author=self.request.user, post=self.get_post())
