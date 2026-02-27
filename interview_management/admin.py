from django.contrib import admin

# Register your models here.
from .models import Candidate, Interview, Feedback
admin.site.register(Candidate)
admin.site.register(Interview)
admin.site.register(Feedback)
