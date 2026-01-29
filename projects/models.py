from django.db import models
from django.utils.text import slugify


class Project(models.Model):

    PROJECT_STATUS = (
        ('completed', 'Completed'),
        ('in_progress', 'In Progress'),
    )

    PROJECT_TYPE = (
        ('web', 'Web Application'),
        ('mobile', 'Mobile Application'),
        ('api', 'API Project'),
        ('ml', 'ML / AI Project'),
    )

    project_title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)

    short_description = models.CharField(max_length=300)
    description = models.TextField()

    tech_stack = models.CharField(max_length=300)
    project_type = models.CharField(max_length=20, choices=PROJECT_TYPE)

    thumbnail = models.ImageField(upload_to="projects/")

    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)

    is_featured = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=PROJECT_STATUS)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.project_title

