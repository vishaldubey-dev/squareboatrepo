from django.shortcuts import render

from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import *
from app.models import *
from .serializers import *
from utils.global_fun import *


# Create your views here.


@authenticate_token
@api_view(['POST'])
def create_jobs(request):
    try:
        req = request.data
        print(req)
        user_info = getattr(request, 'user_data', None)
        id = user_info["id"]
        print(req, id, "datasss...")
        if Employee.objects.filter(id=id).exists():
            data = request.data
            data["userId"] = id
            print(data)
            ser  = JobDetailSerializer(data=data)
            if ser.is_valid():
                ser.save()
                return Response({"message":"Success", "status":200, "data":[]})
            else:
                return Response({"message":str(ser.error), "status":404, "data":[]})
        else:
            return Response({"message":"Invalid Data", "status":404, "data":[]})
    except Exception as e:
        return Response({"message":str(e), "status":500, "data":[]})


@authenticate_token
@api_view(['GET'])
def all_jobs(request):
    try:
        req = request.data
        user_info = getattr(request, 'user_data', None)
        id = user_info["id"]
        if Employee.objects.filter(id=id).exists():
            jobs = JobDetail.objects.all().order_by('-id')
            ser  = JobDetailSerializer(jobs, many=True).data
            return Response({"message":"Success", "status":200, "data":ser})
        else:
            return Response({"message":"Invalid Data", "status":404, "data":[]})
    except Exception as e:
        return Response({"message":str(e), "status":500, "data":[]})



@authenticate_token
@api_view(['POST'])
def apply_jobs(request):
    try:
        req = request.data
        print(req)
        user_info = getattr(request, 'user_data', None)
        id = user_info["id"]
        if Employee.objects.filter(id=id).exists():
            data = request.data
            data["userId"] = id
            print(data)
            emp_data = Employee.objects.filter(id=id).first()
            ser  = JobAppliedSerializer(data=data)
            if ser.is_valid():
                ser.save()
                send_email(emp_data.email)
                return Response({"message":"Success", "status":200, "data":[]})
            else:
                return Response({"message":str(ser.error), "status":404, "data":[]})
        else:
            return Response({"message":"Invalid Data", "status":404, "data":[]})
    except Exception as e:
        return Response({"message":str(e), "status":500, "data":[]})



@authenticate_token
@api_view(['GET'])
def all_applied_jobs(request):
    try:
        req = request.data
        user_info = getattr(request, 'user_data', None)
        id = user_info["id"]
        if Employee.objects.filter(id=id).exists():
            jobs = JobApplied.objects.filter(userId=id).order_by('-id')
            ser  = JobAppliedSerializer(jobs, many=True).data
            return Response({"message":"Success", "status":200, "data":ser})
        else:
            return Response({"message":"Invalid Data", "status":404, "data":[]})
    except Exception as e:
        return Response({"message":str(e), "status":500, "data":[]})




