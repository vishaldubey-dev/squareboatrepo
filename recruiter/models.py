from django.db import models
from app.models import *
# Create your models here.



class JobDetail(models.Model):
    userId         = models.ForeignKey(Employee, on_delete=models.CASCADE, null=True, blank=True) # recruiter
    title          = models.CharField(max_length=200, blank=True)
    description    = models.TextField(blank=True)
    status         = models.BooleanField(default=True)
    createdAt      = models.DateTimeField(auto_now_add=True)
    updatedAt      = models.DateTimeField(auto_now=True)


class JobApplied(models.Model):
    jobId          = models.ForeignKey(JobDetail, on_delete=models.CASCADE, null=True, blank=True) # jobDetail
    userId         = models.ForeignKey(Employee, on_delete=models.CASCADE, null=True, blank=True)  # candidate
    status         = models.BooleanField(default=True)
    createdAt      = models.DateTimeField(auto_now_add=True)
    updatedAt      = models.DateTimeField(auto_now=True)




