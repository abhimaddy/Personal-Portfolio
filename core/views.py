from django.shortcuts import render,redirect
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.permissions import AllowAny
from urllib3 import request
from .models import Certificates, Profile, SocialLink, ContactMessage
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


def home_page(request):
    profile_data = Profile.objects.first()
    return render(request,'core/home.html', {'profile_data': profile_data})
def aboutUs_page(request):
    return render(request,'core/aboutUs.html')
def skills_page(request):
    return render(request,'core/skills.html')
def experience_page(request):
    certificates_data = Certificates.objects.all()
    return render(request,'core/experience.html', {'certificates_data': certificates_data})
def future_page(request):
    return render(request,'core/future.html')
def contactUs_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
        print("Contact message saved to database.")
        email_subject = f"New Contact Message: {subject}"
        email_message = f"""
        Name: {name}
        Email: {email}

        Message:
        {message}
        """

        send_mail(
            email_subject,
            email_message,
            settings.DEFAULT_FROM_EMAIL,   # from
            [settings.ADMIN_EMAIL], # to (YOUR Gmail)
            fail_silently=False,
        )

        return redirect('contactUs_page')
        
    return render(request,'core/contactUs.html')
