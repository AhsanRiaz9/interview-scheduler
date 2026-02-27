from django.db import models

# Create your models here.
class Candidate(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    years_of_experience = models.IntegerField()
    primary_skills = models.TextField()
