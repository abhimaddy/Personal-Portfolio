from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.permissions import AllowAny
from .models import Blog
from .serializers import BlogListSerializer, BlogDetailSerializer


class BlogListAPIView(ListAPIView):
    queryset = Blog.objects.filter(status='published')
    serializer_class = BlogListSerializer
    permission_classes = [AllowAny]


class BlogDetailAPIView(RetrieveAPIView):
    queryset = Blog.objects.filter(status='published')
    serializer_class = BlogDetailSerializer
    lookup_field = 'slug'
    permission_classes = [AllowAny]
