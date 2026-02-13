from django.urls import path, include
from .views import *
from rest_framework.routers import DefaultRouter
from .views import (
    ProfileViewSet,
    SocialLinkViewSet,
    ContactMessageCreateAPIView
)

router = DefaultRouter()
router.register('profile', ProfileViewSet, basename='profile')
router.register('social-links', SocialLinkViewSet, basename='social-links')

urlpatterns = [
    # path('', include(router.urls)),
    path('contact/', ContactMessageCreateAPIView.as_view(), name='contact'),
    path('',home_page,name='home_page'),
    path('aboutUs_page',aboutUs_page,name='aboutUs_page'),
    path('skills_page',skills_page,name='skills_page'),
    path('experience_page',experience_page,name='experience_page'),
    path('future_page',future_page,name='future_page'),
    path('contactUs_page',contactUs_page,name='contactUs_page'),
]
