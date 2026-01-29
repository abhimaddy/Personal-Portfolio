from django.contrib import admin
from .models import Project
from django.utils.html import format_html


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'project_title',
        'project_type',
        'status',
        'is_featured',
        'created_at',
        'thumbnail_preview',
    )

    list_filter = (
        'project_type',
        'status',
        'is_featured',
        'created_at',
    )

    search_fields = (
        'project_title',
        'tech_stack',
        'short_description',
    )

    prepopulated_fields = {
        'slug': ('project_title',)
    }

    readonly_fields = ('thumbnail_preview',)

    ordering = ('-created_at',)

    def thumbnail_preview(self, obj):
        if obj.thumbnail:
            return format_html(
                '<img src="{}" width="80" height="50" style="object-fit: cover; border-radius:4px;" />',
                obj.thumbnail.url
            )
        return "No Image"

    thumbnail_preview.short_description = "Preview"
