from django.db import models

class Profile(models.Model):
    full_name = models.CharField(max_length=100)
    title = models.CharField(max_length=150)  # Full Stack Developer
    bio = models.TextField()
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    resume = models.FileField(upload_to='resume/', blank=True, null=True)

    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name


class SocialLink(models.Model):
    platform = models.CharField(max_length=50)  # GitHub, LinkedIn
    url = models.URLField()
    icon = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.platform


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

class Certificates(models.Model):
    name = models.CharField(max_length=100)
    institution = models.CharField(max_length=150)
    date_obtained = models.DateField()
    certificate_type = models.CharField(max_length=100)  # e.g., "Professional Certificate", "Course Completion"
    certificate_links = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name