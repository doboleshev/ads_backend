from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Ad, Comment
from .serializers import (
    AdSerializer,
    AdListSerializer,
    AdCreateUpdateSerializer,
    CommentSerializer,
    CommentCreateSerializer,
)
from .permissions import IsOwnerOrAdmin, IsCommentOwnerOrAdmin


class AdViewSet(viewsets.ModelViewSet):
    """ViewSet для объявлений"""
    queryset = Ad.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['title']
    ordering_fields = ['created_at', 'price']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return AdListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return AdCreateUpdateSerializer
        return AdSerializer
    
    def get_permissions(self):
        """Настройка permissions в зависимости от действия"""
        if self.action in ['list', 'retrieve']:
            permission_classes = [IsAuthenticatedOrReadOnly]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
        return [permission() for permission in permission_classes]
    
    def perform_create(self, serializer):
        """При создании объявления устанавливаем автора"""
        serializer.save(author=self.request.user)
    
    @action(detail=True, methods=['get', 'post'])
    def comments(self, request, pk=None):
        """Получение списка комментариев и создание нового комментария"""
        ad = self.get_object()
        
        if request.method == 'GET':
            # Для чтения разрешено всем
            comments = ad.comments.all()
            serializer = CommentSerializer(comments, many=True)
            return Response(serializer.data)
        
        elif request.method == 'POST':
            # Для создания нужна аутентификация
            if not request.user.is_authenticated:
                return Response(
                    {'detail': 'Учетные данные не были предоставлены.'},
                    status=status.HTTP_401_UNAUTHORIZED
                )
            serializer = CommentCreateSerializer(data={'text': request.data.get('text')})
            if serializer.is_valid():
                serializer.save(author=request.user, ad=ad)
                return Response(CommentSerializer(serializer.instance).data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CommentViewSet(viewsets.ModelViewSet):
    """ViewSet для комментариев"""
    queryset = Comment.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly, IsCommentOwnerOrAdmin]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return CommentCreateSerializer
        return CommentSerializer
    
    def get_permissions(self):
        """Настройка permissions в зависимости от действия"""
        if self.action in ['list', 'retrieve']:
            permission_classes = [IsAuthenticatedOrReadOnly]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsAuthenticated, IsCommentOwnerOrAdmin]
        return [permission() for permission in permission_classes]
    
    def perform_create(self, serializer):
        """При создании комментария устанавливаем автора"""
        serializer.save(author=self.request.user)
