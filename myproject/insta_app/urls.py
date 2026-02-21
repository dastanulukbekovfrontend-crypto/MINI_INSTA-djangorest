from django.urls import path, include
from rest_framework import routers
from .views import (
    UserViewSet,
    FollowViewSet,
    HashtagViewSet,
    PostViewSet,
    PostContentViewSet,
    PostLikeViewSet,
    CommentViewSet,
    CommentLikeViewSet,
    FavoriteViewSet,
    FavoriteItemViewSet
)

router = routers.DefaultRouter()

router.register(r'users', UserViewSet)
router.register(r'follows', FollowViewSet)
router.register(r'hashtags', HashtagViewSet)
router.register(r'posts', PostViewSet)
router.register(r'post-contents', PostContentViewSet)
router.register(r'post-likes', PostLikeViewSet)
router.register(r'comments', CommentViewSet)
router.register(r'comment-likes', CommentLikeViewSet)
router.register(r'favorites', FavoriteViewSet)
router.register(r'favorite-items', FavoriteItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
]