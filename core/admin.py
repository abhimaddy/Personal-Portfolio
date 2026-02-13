from django.contrib import admin
from .models import Certificates, Profile, SocialLink, ContactMessage

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'location')

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('platform', 'url')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('email', 'subject', 'created_at')

@admin.register(Certificates)
class CertificatesAdmin(admin.ModelAdmin):
    list_display = ('name', 'institution', 'date_obtained', 'certificate_type')
