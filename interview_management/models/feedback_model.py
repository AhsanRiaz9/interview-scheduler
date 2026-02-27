from django.db import models
from .interview_model import Interview
from django.core.validators import MinValueValidator, MaxValueValidator

class Feedback(models.Model):
    interview = models.OneToOneField(Interview, on_delete=models.CASCADE)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    strengths = models.TextField()
    areas_of_improvement = models.TextField()

