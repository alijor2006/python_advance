import secrets

from datetime import timedelta

from django.contrib.auth.hashers import check_password, make_password
from django.utils import timezone

from .models import PhoneOTP


OTP_LENGTH = 6
OTP_EXPIRY_MINUTES = 2
OTP_MAX_ATTEMPTS = 5
OTP_COOLDOWN_SECONDS = 60


def generate_otp(phone):
    """
    Generate a secure OTP and store its hash.
    Prevent repeated requests within the cooldown period.
    """

    # Check cooldown period
    last_otp = PhoneOTP.objects.filter(
        phone=phone
    ).order_by("-created_at").first()

    if last_otp is not None:

        elapsed_seconds = (
            timezone.now() - last_otp.created_at
        ).total_seconds()

        if elapsed_seconds < OTP_COOLDOWN_SECONDS:
            remaining_seconds = int(
                OTP_COOLDOWN_SECONDS - elapsed_seconds
            ) + 1

            raise ValueError(
                f"Please wait {remaining_seconds} seconds "
                "before requesting another OTP."
            )

    # Invalidate previous unused OTPs
    PhoneOTP.objects.filter(
        phone=phone,
        is_used=False
    ).update(is_used=True)

    # Generate secure OTP
    code = str(
        secrets.randbelow(900000) + 100000
    )

    # Hash OTP
    code_hash = make_password(code)

    # Set expiration time
    expires_at = timezone.now() + timedelta(
        minutes=OTP_EXPIRY_MINUTES
    )

    # Save OTP
    PhoneOTP.objects.create(
        phone=phone,
        code_hash=code_hash,
        expires_at=expires_at,
    )

    return code


def verify_otp(phone, code):
    """
    Verify OTP validity, expiration and attempt limit.
    """

    otp = PhoneOTP.objects.filter(
        phone=phone,
        is_used=False
    ).first()

    if otp is None:
        return False

    # Check expiration
    if timezone.now() >= otp.expires_at:
        otp.is_used = True
        otp.save(update_fields=["is_used"])
        return False

    # Check maximum attempts
    if otp.attempts >= OTP_MAX_ATTEMPTS:
        otp.is_used = True
        otp.save(update_fields=["is_used"])
        return False

    # Check OTP hash
    if not check_password(code, otp.code_hash):

        otp.attempts += 1

        if otp.attempts >= OTP_MAX_ATTEMPTS:
            otp.is_used = True

        otp.save(
            update_fields=["attempts", "is_used"]
        )

        return False

    # OTP is correct
    otp.is_used = True
    otp.save(update_fields=["is_used"])

    return True