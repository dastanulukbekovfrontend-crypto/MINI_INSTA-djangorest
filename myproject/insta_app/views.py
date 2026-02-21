from .models import UserProfile, Follow, Hashtag, Post, PostContent, PostLike, Comment, CommentLike, Favorite, FavoriteItem
from .serializers import (
    UserProfileSerializer, FollowSerializer, HashtagSerializer,
    PostSerializer, PostContentSerializer, PostLikeSerializer,
    CommentSerializer, CommentLikeSerializer,
    FavoriteSerializer, FavoriteItemSerializer
)
from .filters import PostFilter, CommentFilter, PostLikeFilter
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .pagination import CommentPagination, CommentLikePagination

class UserViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    search_fields = ['username', 'phone_number']
    ordering_fields = ['date_register']


class FollowViewSet(viewsets.ModelViewSet):
    queryset = Follow.objects.all()
    serializer_class = FollowSerializer
    filter_backends = [DjangoFilterBackend]

    filterset_fields = ['following', 'follower']


class HashtagViewSet(viewsets.ModelViewSet):
    queryset = Hashtag.objects.all()
    serializer_class = HashtagSerializer
    filter_backends = [filters.SearchFilter]

    search_fields = ['hashtag_name']


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]

    filterset_fields = ['author']
    ordering_fields = ['created_model']


class PostContentViewSet(viewsets.ModelViewSet):
    queryset = PostContent.objects.all()
    serializer_class = PostContentSerializer


class PostLikeViewSet(viewsets.ModelViewSet):
    queryset = PostLike.objects.all()
    serializer_class = PostLikeSerializer
    filter_backends = [DjangoFilterBackend]

    filterset_fields = ['post', 'user', 'like']


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    filter_backends = [DjangoFilterBackend]
    pagination_class = CommentPagination
    filterset_fields = ['post', 'user']


class CommentLikeViewSet(viewsets.ModelViewSet):
    queryset = CommentLike.objects.all()
    serializer_class = CommentLikeSerializer
    filter_backends = [DjangoFilterBackend]
    pagination_class = CommentLikePagination

    filterset_fields = ['comment', 'user', 'like']


class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer
    filter_backends = [DjangoFilterBackend]

    filterset_fields = ['user']


class FavoriteItemViewSet(viewsets.ModelViewSet):
    queryset = FavoriteItem.objects.all()
    serializer_class = FavoriteItemSerializer
    filter_backends = [DjangoFilterBackend]

    filterset_fields = ['favorite', 'post']


