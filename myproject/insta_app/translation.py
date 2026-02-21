from .models import Hashtag, Post, Comment
from modeltranslation.translator import TranslationOptions,register

@register(Hashtag)
class HashtagTranslationOptions(TranslationOptions):
    fields = ('hashtag_name',)


@register(Post)
class PostTranslationOptions(TranslationOptions):
    fields = ('description',)

@register(Comment)
class CommentTranslationOptions(TranslationOptions):
    fields = ('text',)
