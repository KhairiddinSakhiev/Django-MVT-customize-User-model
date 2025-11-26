from .models import ConfirmEmailCode
from django.core.mail import send_mail
from django.conf import settings


def generate_confirmation_code(user):
    code_exists = ConfirmEmailCode.objects.filter(user=user)
    if code_exists:
        code_exists.delete()
    code = ConfirmEmailCode.objects.create(user=user)
    return code



def send_confirmation_code(user):
    confirm_code = generate_confirmation_code(user)
    try:
        send_mail(
            subject=f"Hello mr(s) {user.username} to my very dangerous web application. Please confirm your email with this code:",
            message=f"<h1> {confirm_code.code_number} </h1>",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[user.email]
        )
        return {
            "status":200,
            "message":"Code sent successfully!"
        }
    except Exception as err:
        return {
            "status":400,
            "message":str(err)
        }