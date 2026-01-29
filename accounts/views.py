# accounts/views.py
from rest_framework.generics import RetrieveAPIView
from .models import Profile
from .serializers import ProfileSerializer

class ProfileAPIView(RetrieveAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer

    def get_object(self):
        return Profile.objects.first()
