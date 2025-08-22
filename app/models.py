from django.db import models

# Create your models here.




class Employee(models.Model):
    userName       = models.CharField(max_length=200, blank=True)
    email          = models.CharField(max_length=200)
    phone          = models.CharField(max_length=50, blank=True)
    role           = models.CharField(max_length=50)   #candidate / recruiter
    activeStatus   = models.BooleanField(default=True)
    password       = models.CharField(max_length=200)
    accessToken    = models.TextField(blank=True)
    createdAt      = models.DateTimeField(auto_now_add=True)
    updatedAt      = models.DateTimeField(auto_now=True)





