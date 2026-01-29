from django.contrib import admin
from .models import Blog

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'is_featured', 'created_at')
    list_filter = ('status', 'is_featured')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'content')
