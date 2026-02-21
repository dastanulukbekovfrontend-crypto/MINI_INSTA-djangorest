from django.contrib import admin
from .models import *


class PostContentInline(admin.TabularInline):
    model = PostContent
    extra = 1


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    inlines = [PostContentInline]


@admin.register(PostContent)
class PostContentAdmin(admin.ModelAdmin):
    pass


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    pass


admin.site.register(UserProfile)
admin.site.register(Follow)
admin.site.register(Hashtag)
admin.site.register(PostLike)
admin.site.register(CommentLike)
admin.site.register(Favorite)
admin.site.register(FavoriteItem)