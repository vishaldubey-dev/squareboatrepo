

from cryptography.fernet import Fernet
import base64
import os, sys
from pathlib import Path
import json

from rest_framework.response import Response
from django.http import JsonResponse
from functools import wraps

from squareboat import settings
from app.models import *


key = settings.SECRET_KEY
cipher_suite = Fernet(key)

def encrypt_token(data):
    data = json.dumps(data)
    print("enctrupt...",data)
    encrypted_data = cipher_suite.encrypt(data.encode())
    return base64.b64encode(encrypted_data).decode()


def decrypt_token(encrypted_data):
    try:
        str_token = encrypted_data
        print(str_token)
        encrypted_data = base64.b64decode(encrypted_data)
        print("vvv",encrypted_data)
        decrypted_data = cipher_suite.decrypt(encrypted_data)
        print("sss",decrypted_data)
        data = json.loads(decrypted_data.decode())
        print("data decrpit", data, type(data))
        status = None
        if "id" in data:
            if Employee.objects.filter(id=data["id"], activeStatus=True, accessToken=str_token).exists():
                status = data
        return status
    except Exception as e:
        return None



def authenticate_custom_token(requestt):
    if 'HTTP_AUTHORIZATION' in requestt.META:
        auth_header = requestt.META['HTTP_AUTHORIZATION']
        parts = auth_header.split()
        if len(parts) == 2 and parts[0].lower() == 'bearer':
            bearer_token = parts[1]
            authenticated = decrypt_token(bearer_token)
            if authenticated:  # Assume this returns None or dict
                requestt.user_data = authenticated
                return 200
        else:
            authenticated = 401
    else:
        authenticated = 401
    return authenticated


def authenticate_token(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        print("authh called..!!")
        authenticated = authenticate_custom_token(request)
        if authenticated == 200:
            return view_func(request, *args, **kwargs)
        else:
            return JsonResponse({"message": "Unauthorized", "status":401, "data":[]})
    return _wrapped_view




#############

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
def send_email(receiver_email):
    # Sender and Receiver
    sender_email = "honeybeeofficial2020@gmail.com"
    # receiver_email = "honeybeeofficial2020@gmail.com"
    password = "xmyb gdbl sbsv khrr"  # Use App Password, not your Gmail password

    # Create the email
    msg = MIMEMultipart()
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["Subject"] = "Test Email from Python"

    # Body
    body = "Hello, this is a test email sent from Python!"
    msg.attach(MIMEText(body, "plain"))

    try:
        # Connect to Gmail SMTP
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, password)

        # Send email
        server.sendmail(sender_email, receiver_email, msg.as_string())
        print("Email sent successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        server.quit()

    return "success"

