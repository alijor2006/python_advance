from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class CustomUserManager(BaseUserManager):

    def create_user(self, phone, password=None, **extra_fields):
        if not phone:
            raise ValueError("Phone number is required")

        user = self.model(phone=phone, **extra_fields)

        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()

        user.save(using=self._db)
        return user

    def create_superuser(self, phone, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True")

        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True")

        return self.create_user(phone, password, **extra_fields)


class CustomUser(AbstractUser):

    username = None

    phone = models.CharField(
        max_length=15,
        unique=True,
        verbose_name="Phone number"
    )

    USERNAME_FIELD = "phone"
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.phone

class PhoneOTP(models.Model):

    phone = models.CharField(
        max_length=15,
        db_index=True,
        verbose_name="Phone number"
    )

    code_hash = models.CharField(
        max_length=128,
        verbose_name="OTP hash"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created at"
    )

    expires_at = models.DateTimeField(
        verbose_name="Expiration time"
    )

    attempts = models.PositiveSmallIntegerField(
        default=0,
        verbose_name="Failed attempts"
    )

    is_used = models.BooleanField(
        default=False,
        verbose_name="Used"
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Phone OTP"
        verbose_name_plural = "Phone OTPs"

    def __str__(self):
        return f"{self.phone} - {self.created_at}"