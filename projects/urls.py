from django.urls import path
from .views import *
from .views import (
    ProjectListAPIView,
    FeaturedProjectAPIView,
    ProjectDetailAPIView,
)

urlpatterns = [
    path('', ProjectListAPIView.as_view(), name='project-list'),
    path('featured/', FeaturedProjectAPIView.as_view(), name='featured-projects'),
    path('<slug:slug>/', ProjectDetailAPIView.as_view(), name='project-detail'),
    
    path('projects_page',projects_page,name='projects_page'),
]






