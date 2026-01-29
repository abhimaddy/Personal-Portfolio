from rest_framework import serializers
from .models import Project


class ProjectListSerializer(serializers.ModelSerializer):
    thumbnail_url = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            'id',
            'project_title',
            'slug',
            'short_description',
            'tech_stack',
            'project_type',
            'thumbnail_url',
            'is_featured',
        ]

    def get_thumbnail_url(self, obj):
        request = self.context.get('request')
        if obj.thumbnail and request:
            return request.build_absolute_uri(obj.thumbnail.url)
        return None


class ProjectDetailSerializer(serializers.ModelSerializer):
    thumbnail_url = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            'id',
            'project_title',
            'slug',
            'short_description',
            'description',
            'tech_stack',
            'project_type',
            'thumbnail_url',
            'github_url',
            'live_url',
            'status',
            'created_at',
            'updated_at',
        ]

    def get_thumbnail_url(self, obj):
        request = self.context.get('request')
        if obj.thumbnail and request:
            return request.build_absolute_uri(obj.thumbnail.url)
        return None
