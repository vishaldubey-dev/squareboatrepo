from django.contrib import admin
from .models import *
from candidate.models import *
from recruiter.models import *


# Register your models here.


admin.site.register(Employee)
admin.site.register(JobDetail)
admin.site.register(JobApplied)