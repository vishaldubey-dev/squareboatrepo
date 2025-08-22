from django.urls import path
from .views import *

urlpatterns = [
    path('api/all_jobs', all_jobs, name='all_jobs'),
    path('api/create_jobs', create_jobs, name='create_jobs'),
    path('api/apply_jobs', apply_jobs, name='apply_jobs'),
    path('api/all_applied_jobs', all_applied_jobs, name='all_applied_jobs')

]