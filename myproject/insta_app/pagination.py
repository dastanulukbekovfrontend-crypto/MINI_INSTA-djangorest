from rest_framework.pagination import PageNumberPagination

class CommentPagination(PageNumberPagination):
    page_size = 8


class CommentLikePagination(PageNumberPagination):
    page_size = 5