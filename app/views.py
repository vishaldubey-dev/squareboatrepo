from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import *
from .serializers import *
from utils.global_fun import *

# Create your views here.


@api_view(['POST'])
def signup(request):
    try:
        print("api called...!!!!", request.data)
        req = request.data
        email= req['email']
        role = req['role']
        password = req['password']
        if email != "" and password != "":
            if not Employee.objects.filter(email=email, role=role).exists():
                ser = EmployeeSerializer(data=request.data)
                if ser.is_valid():
                    obj = ser.save()
                else:
                    return Response({"message":str(ser.errors), "status":404, "data":[]})
            else:
                obj = Employee.objects.filter(email=email, role=role).first()
            obj.activeStatus = True
            obj.save()

            # context = {"token":token}
            return Response({"message":"Success", "status":200, "data":[]})
        else:
            return Response({"message":"Invalid Email and Password", "status":404, "data":[]})
    except Exception as e:
        return Response({"message":str(e), "status":500, "data":[]})




@api_view(['POST'])
def login(request):
    try:
        req = request.data
        email = req['email']
        role  = req['role']
        password  = req['password']
        if email != "" and password != "":
            if Employee.objects.filter(email=email, role=role).exists():
                emp = Employee.objects.filter(email=email, role=role).first()
                token_data = {"id":emp.id}
                token = encrypt_token(token_data)
                print("token..", token)
                emp.accessToken = token
                emp.save()
                context = {"token":emp.accessToken}
                return Response({"message":"Success", "status":200, "data":[context]})
            else:
                return Response({"message":"Invalid Credentials", "status":404, "data":[]})
        else:
            return Response({"message":"Invalid Email and Password", "status":404, "data":[]})
    except Exception as e:
        return Response({"message":str(e), "status":500, "data":[]})



@authenticate_token
@api_view(['POST'])
def logout(request):
    try:
        req = request.data
        user_info = getattr(request, 'user_data', None)
        id = user_info["id"]
        if Employee.objects.filter(id=id).exists():
            Employee.objects.filter(id=id).update(accessToken="")
            return Response({"message":"Success", "status":200, "data":[]})
        else:
            return Response({"message":"Invalid Data", "status":404, "data":[]})
    except Exception as e:
        return Response({"message":str(e), "status":500, "data":[]})

