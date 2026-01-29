from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from projects.models import Project

#Create test data (TestCase)
class ProjectAPITestCase(APITestCase):

    def setUp(self):
        self.project = Project.objects.create(
            project_title="Test Project",
            slug="test-project",
            short_description="Test short description",
            description="Full description",
            tech_stack="Django, DRF",
            project_type="web",
            status="completed",
            is_featured=True,
        )
        
    #Test Project List API   
    def test_project_list_api(self):
        url = reverse('project-list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(response.data['count'], 1)

    #Test Project Detail API
    def test_project_detail_api(self):
        url = reverse('project-detail', args=[self.project.slug])
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['slug'], self.project.slug)

    #Test Invalid Slug (404)
    def test_invalid_project_slug(self):
        url = reverse('project-detail', args=['invalid-slug'])
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)



