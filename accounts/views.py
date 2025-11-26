from django.shortcuts import render, redirect, HttpResponse
from .models import CustomUser as User, ConfirmEmailCode
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.hashers import make_password
from .helpers import *
import time

def register_view(request):
    if request.method == "GET":
        return render(request, "register.html")
    elif request.method == "POST":
        username = request.POST.get("username", None)
        email = request.POST.get("email", None)
        password = request.POST.get("password", None)
        confirm = request.POST.get("confirm_password", None)
        if not username or not email or not password:
            return render(request, "register.html", context={
                "username":username,
                "email":email,
                "error":"All fields are required!"
            })
        if password != confirm:
            return render(request, "register.html", context={
                "username":username,
                "email":email,
                "error":"Passwords do not match!"
            })
            
        hash_password = make_password(password)
        # user = User(username=username, email=email, password=hash_password)
        user = User.objects.create_user(email=email, password=password, username=username)
        user.save()
        is_sent = send_confirmation_code(user)
        if is_sent["status"] == 200:
            return redirect("confirm")
        return HttpResponse(is_sent["message"])


def login_view(request):
    if request.method == "GET":
        return render(request, "login.html")
    elif request.method == "POST":
        email = request.POST.get("email", None)
        password = request.POST.get("password", None)
        if not email or not  password:
            return render(request, "register.html", context={
                "username":email,
                "error":"Email must be set"
            })
        print(email, password)
        user = authenticate(request, email=email, password=password)
        print(user)
        if user:
            login(request, user=user)
            return redirect("/")
        return render(request, "login.html", context={
                "username":email,
                "error":"invalid credentials!"
            })
        

def logout_view(request):
    try:
        logout(request)
        return redirect("login")
    except Exception as err:
        return HttpResponse(str(err))



def confirm_user_email(request):
    if request.method == "GET":
        return render(request, "confirm_email.html")
    elif request.method == "POST":
        code_number = request.POST.get("code", None)
        print(code_number)
        confirm_object = ConfirmEmailCode.objects.filter(code_number=code_number).first()
        print(confirm_object)
        current_time = time.time()
        print("expire: ", float(confirm_object.expired_time))
        print("current: ", current_time)
        print("current: ", type(current_time))
        print(float(confirm_object.expired_time) >= current_time)
        if code_number != confirm_object.code_number:
            return HttpResponse("Invalid code or expired code")
        if float(confirm_object.expired_time) <= current_time:
            return redirect("confirm")
        user = confirm_object.user
        user.is_active=True
        user.save()
        confirm_object.delete()
        print(user)
        return redirect("login")
        
        