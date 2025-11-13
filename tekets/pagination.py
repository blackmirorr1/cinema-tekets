from rest_framework.pagination import PageNumberPagination

class Paginationlist( PageNumberPagination):
    page_size=10
    page_query_param=page_size
    max_page_size=200