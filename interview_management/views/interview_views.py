from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from interview_management.models.interview_model import Interview
from interview_management.serializers import ScheduleInterviewSerializer, InterviewSerializer
from rest_framework import status

class ScheduleInterviewView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ScheduleInterviewSerializer(
            data=request.data, 
            context={'request': request}
        )
        
        if serializer.is_valid():
            serializer.save(interviewer=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class InterviewListView(ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = InterviewSerializer

    def get_queryset(self):
        user = self.request.user
        return Interview.objects.filter(interviewer=user).select_related('candidate', 'interviewer', 'feedback')
    
class InterviewDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, interview_id):
        try:
            interview = Interview.objects.select_related('candidate', 'interviewer', 'feedback').get(pk=interview_id, interviewer=request.user)
            serializer = InterviewSerializer(interview)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Interview.DoesNotExist:
            return Response({"error": "Interview not found or you are not the interviewer."}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, interview_id):
        try:
            interview = Interview.objects.get(pk=interview_id, interviewer=request.user)
        except Interview.DoesNotExist:
            return Response({"error": "Interview not found or you are not the interviewer."}, status=status.HTTP_404_NOT_FOUND)

        interview_status = request.data.get('status')
        if interview_status not in ['Scheduled', 'Completed']:
            return Response({"error": "Invalid status value."}, status=status.HTTP_400_BAD_REQUEST)

        interview.status = interview_status
        interview.save()
        return Response({"message": "Interview status updated successfully."}, status=status.HTTP_200_OK)

