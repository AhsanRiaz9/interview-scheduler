from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from authentication.models import CustomUser as User
from rest_framework_simplejwt.tokens import RefreshToken
from django.utils import timezone
from datetime import timedelta

from ..models import Interview, Candidate

class InterviewAPITestCase(APITestCase):

    def setUp(self):
        # Create user (interviewer)
        self.user = User.objects.create_user(
            email="test@gmail.com",
            password="password123"
        )

        # Generate JWT token
        refresh = RefreshToken.for_user(self.user)
        self.client.credentials(
            HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}'
        )

        # Create candidate
        self.candidate = Candidate.objects.create(
            name="John",
            email="john@gmail.com",
            years_of_experience=3,
            primary_skills="Python, Django"
        )

        self.schedule_url = "/api/schedule-interview/"
    
    def test_cannot_schedule_overlapping_interviews(self):
        interview_time = timezone.now() + timedelta(days=1)

        # First interview (valid)
        Interview.objects.create(
            candidate=self.candidate,
            interviewer=self.user,
            scheduled_at=interview_time,
            status="Scheduled"
        )

        # Try to schedule another interview at same time
        data = {
            "candidate": self.candidate.id,
            "scheduled_at": interview_time.isoformat(),
            "status": "Scheduled"
        }

        response = self.client.post(self.schedule_url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        # self.assertIn("non_field_errors", response.data)

    def test_schedule_interview_successfully(self):
        interview_time = timezone.now() + timedelta(days=1)

        data = {
            "candidate": self.candidate.id,
            "scheduled_at": interview_time.isoformat(),
            "status": "Scheduled"
        }

        response = self.client.post(self.schedule_url, data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["status"], "Scheduled")
        self.assertEqual(
            Interview.objects.count(),
            1
        )