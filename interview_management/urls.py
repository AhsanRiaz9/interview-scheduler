from rest_framework.routers import DefaultRouter
from django.urls import path, include

from interview_management.views import (
    CandidateViewSet, SubmitFeedbackView, 
    ScheduleInterviewView, InterviewListView, InterviewDetailView
)


router = DefaultRouter()
router.register(r'candidates', CandidateViewSet, basename='candidate')

urlpatterns =[
    path('', include(router.urls)),
    path('schedule-interview/', ScheduleInterviewView.as_view(), name='schedule-interview'),
    path('submit-feedback/', SubmitFeedbackView.as_view(), name='submit-feedback'),
    path('interviews/', InterviewListView.as_view(), name='interview-list'),
    path('interviews/<int:interview_id>/', InterviewDetailView.as_view(), name='interview-detail'),
]