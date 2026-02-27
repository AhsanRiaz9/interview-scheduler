from rest_framework import serializers
from interview_management.models import Interview, Candidate, Feedback
from authentication.serializers import CustomUserSerializer

from test_project.settings import INTERVIEW_TIME_DURATION
from datetime import timedelta 

class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = '__all__'

class ScheduleInterviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Interview
        fields = ['candidate', 'scheduled_at', 'status']

    def validate(self, data):
        # The view will pass the request user in the context
        user = self.context['request'].user
        scheduled_at = data.get('scheduled_at')

        # Rule: Time-based validation (Prevent overlapping within INTERVIEW_TIME_DURATION)
        start_time = scheduled_at - timedelta(minutes=INTERVIEW_TIME_DURATION)
        end_time = scheduled_at + timedelta(minutes=INTERVIEW_TIME_DURATION)

        if Interview.objects.filter(
            interviewer=user,
            scheduled_at__range=(start_time, end_time)
        ).exists():
            raise serializers.ValidationError("You already have an interview scheduled around this time.")
        
        return data

class SubmitFeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = '__all__'

class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = '__all__'

class InterviewSerializer(serializers.ModelSerializer):
    feedback = FeedbackSerializer()
    interviewer = CustomUserSerializer()
    candidate = CandidateSerializer()
    
    class Meta:
        model = Interview
        fields = '__all__'
