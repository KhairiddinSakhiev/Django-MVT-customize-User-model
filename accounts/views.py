from django.shortcuts import render, redirect, HttpResponse
from .models import CustomUser as User
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.hashers import make_password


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
        user = User(username=username, email=email, password=hash_password)
        # user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        return redirect("login")


def login_view(request):
    if request.method == "GET":
        return render(request, "login.html")
    elif request.method == "POST":
        username = request.POST.get("username", None)
        password = request.POST.get("password", None)
        if not username or not  password:
            return render(request, "register.html", context={
                "username":username,
                "error":"Username must be set"
            })
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user=user)
            return redirect("/")
        return render(request, "login.html", context={
                "username":username,
                "error":"invalid credentials!"
            })
        

def logout_view(request):
    try:
        logout(request)
        return redirect("login")
    except Exception as err:
        return HttpResponse(str(err))