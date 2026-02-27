from django.db import models
from .candidate_model import Candidate
from authentication.models import CustomUser

# Create your models here.
class Interview(models.Model):
    STATUS_CHOICES = [
        ('Scheduled', 'Scheduled'),
        ('Completed', 'Completed'),
    ]
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, unique=True)
    interviewer = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    scheduled_at = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Scheduled')

    class Meta:
        unique_together = ('interviewer', 'scheduled_at')

