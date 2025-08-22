from rest_framework import serializers
from .models import Employee
import datetime



class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Employee
        fields = "__all__"