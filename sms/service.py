from django.core.mail import send_mail
from .utils import generate_otp_code
from django.conf import settings
def send_otp(email):
    otp = generate_otp_code()
    send_mail(
        subject='OTP Code Verify Account',
        message=f'Your OTP is {otp}\n It will expire in 5 minutes',
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[email],
    )
