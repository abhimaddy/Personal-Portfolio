from django.urls import path, include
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
    path('', include(router.urls)),
    path('contact/', ContactMessageCreateAPIView.as_view(), name='contact'),
]
