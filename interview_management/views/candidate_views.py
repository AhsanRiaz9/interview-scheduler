from rest_framework import viewsets
from interview_management.models.candidate_model import Candidate
from interview_management.serializers import CandidateSerializer
from rest_framework.permissions import IsAuthenticated

class CandidateViewSet(viewsets.ModelViewSet):
    queryset = Candidate.objects.all()
    serializer_class = CandidateSerializer
    permission_classes = [IsAuthenticated]
