from rest_framework import serializers
from .models import *
import datetime



class JobDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model  = JobDetail
        fields = "__all__"


class JobAppliedSerializer(serializers.ModelSerializer):
    class Meta:
        model  = JobApplied
        fields = "__all__"