from django.urls import path
from .views import register_view, login_view, logout_view, confirm_user_email

urlpatterns = [
    path("register/", register_view, name="register"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("confirm/", confirm_user_email, name="confirm"),
]
