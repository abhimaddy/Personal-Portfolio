from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.permissions import AllowAny
from .models import Profile, SocialLink, ContactMessage
from django.core.mail import send_mail
from django.conf import settings
from .serializers import (
    ProfileSerializer,
    SocialLinkSerializer,
    ContactMessageSerializer
)
from rest_framework.generics import CreateAPIView

from .models import ContactMessage
from .serializers import ContactMessageSerializer


class ProfileViewSet(ReadOnlyModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [AllowAny]


class SocialLinkViewSet(ReadOnlyModelViewSet):
    queryset = SocialLink.objects.all()
    serializer_class = SocialLinkSerializer
    permission_classes = [AllowAny]


class ContactMessageCreateAPIView(CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [AllowAny]

    
    def perform_create(self, serializer):
        contact = serializer.save()

        # Email to Admin
        subject = f"New Contact Message: {contact.subject}"
        message = f"""
        Name: {contact.name}
        Email: {contact.email}

        Message:
        {contact.message}
        """

        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.ADMIN_EMAIL],
            fail_silently=False,
        )
        
            # Auto-reply to user
        send_mail(
            subject="Thanks for contacting me!",
            message="Hi, thanks for reaching out. I’ll get back to you shortly.",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[contact.email],
            fail_silently=True,
        )
