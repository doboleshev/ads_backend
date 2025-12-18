from rest_framework import serializers
from .models import Ad, Comment
from users.serializers import UserSerializer


class CommentSerializer(serializers.ModelSerializer):
    """Сериализатор для комментария"""
    author = UserSerializer(read_only=True)
    
    class Meta:
        model = Comment
        fields = ('id', 'text', 'author', 'ad', 'created_at')
        read_only_fields = ('id', 'author', 'created_at')


class CommentCreateSerializer(serializers.ModelSerializer):
    """Сериализатор для создания комментария"""
    
    class Meta:
        model = Comment
        fields = ('text', 'ad')
        extra_kwargs = {
            'ad': {'required': False}  # ad может быть передан через URL или в данных
        }


class AdSerializer(serializers.ModelSerializer):
    """Сериализатор для объявления"""
    author = UserSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    
    class Meta:
        model = Ad
        fields = ('id', 'title', 'price', 'description', 'author', 'created_at', 'comments')
        read_only_fields = ('id', 'author', 'created_at')


class AdListSerializer(serializers.ModelSerializer):
    """Сериализатор для списка объявлений (без комментариев)"""
    author = UserSerializer(read_only=True)
    
    class Meta:
        model = Ad
        fields = ('id', 'title', 'price', 'description', 'author', 'created_at')
        read_only_fields = ('id', 'author', 'created_at')


class AdCreateUpdateSerializer(serializers.ModelSerializer):
    """Сериализатор для создания и обновления объявления"""
    
    class Meta:
        model = Ad
        fields = ('title', 'price', 'description')
