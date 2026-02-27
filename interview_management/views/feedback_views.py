from rest_framework import status
from rest_framework.views import APIView, Response
from interview_management.models import Interview, Feedback
from interview_management.serializers import FeedbackSerializer
from rest_framework.permissions import IsAuthenticated

class SubmitFeedbackView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        data = request.data
        serializer = FeedbackSerializer(data=request.data)
        if serializer.is_valid():
            user = request.user
            interview = Interview.objects.filter(pk=data.get('interview')).select_related('interviewer').first()
            if interview.interviewer.id != user.id:
                return Response({"error": "You are not authorized to submit feedback for this interview."}, status=status.HTTP_403_FORBIDDEN)
            if interview.status != 'Completed':
                return Response({"error": "Feedback can only be submitted for completed interviews."}, status=status.HTTP_400_BAD_REQUEST)
            feedback = Feedback.objects.filter(interview=interview).first()
            if feedback:
                return Response({"error": "Feedback already submitted for this interview."}, status=status.HTTP_400_BAD_REQUEST)
            serializer.save(interview=interview)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)