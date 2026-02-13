from django.shortcuts import render
from rest_framework import generics
from .models import Project
from .serializers import (
    ProjectListSerializer,
    ProjectDetailSerializer
)
from .pagination import ProjectPagination
from rest_framework.permissions import AllowAny


class ProjectListAPIView(generics.ListAPIView):
    """
    API to list all completed projects
    """
    queryset = Project.objects.filter(status='completed')
    serializer_class = ProjectListSerializer
    pagination_class = ProjectPagination
    permission_classes = [AllowAny]


class FeaturedProjectAPIView(generics.ListAPIView):
    """
    API to list featured projects
    """
    queryset = Project.objects.filter(
        is_featured=True,
        status='completed'
    )
    serializer_class = ProjectListSerializer
    pagination_class = ProjectPagination
    permission_classes = [AllowAny]
    


class ProjectDetailAPIView(generics.RetrieveAPIView):
    """
    API to retrieve a single project by slug
    """
    queryset = Project.objects.filter(status='completed')
    serializer_class = ProjectDetailSerializer
    lookup_field = 'slug'
    permission_classes = [AllowAny]



def projects_page(request):
    projects = Project.objects.filter(status='completed')
    tech_stacks = list(Project.objects.filter(status='completed').values_list('tech_stack', flat=True).distinct())
    return render(request,'projects/projects.html', {'projects': projects, 'tech_stacks': tech_stacks})