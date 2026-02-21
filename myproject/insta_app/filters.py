from django_filters import FilterSet, CharFilter, DateTimeFilter, NumberFilter
from .models import Post, Comment, PostLike


class PostFilter(FilterSet):
    author = NumberFilter(field_name='author__id')
    author_username = CharFilter(field_name='author__username', lookup_expr='icontains')
    hashtag = CharFilter(field_name='hashtag__hashtag_name', lookup_expr='icontains')

    created_after = DateTimeFilter(field_name='created_model', lookup_expr='gte')
    created_before = DateTimeFilter(field_name='created_model', lookup_expr='lte')

    class Meta:
        model = Post
        fields = ['author', 'author_username', 'hashtag']


class CommentFilter(FilterSet):
    post = NumberFilter(field_name='post__id')
    user = NumberFilter(field_name='user__id')

    class Meta:
        model = Comment
        fields = ['post', 'user']


class PostLikeFilter(FilterSet):
    post = NumberFilter(field_name='post__id')
    user = NumberFilter(field_name='user__id')
    like = CharFilter(field_name='like')

    class Meta:
        model = PostLike
        fields = ['post', 'user', 'like']