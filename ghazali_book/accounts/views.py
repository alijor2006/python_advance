from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from .forms import PhoneLoginForm, OTPVerificationForm
from .services import generate_otp, verify_otp
from .models import CustomUser


def request_otp(request):

    if request.method == "POST":
        form = PhoneLoginForm(request.POST)

        if form.is_valid():
            phone = form.cleaned_data["phone"]

            try:
                code = generate_otp(phone)

            except ValueError as error:
                form.add_error(None, str(error))

            else:
                request.session["otp_phone"] = phone

                # Development only
                print(f"Development OTP for {phone}: {code}")

                return redirect("accounts:verify")

    else:
        form = PhoneLoginForm()

    return render(
        request,
        "accounts/request_otp.html",
        {"form": form},
    )


def verify_otp_view(request):

    phone = request.session.get("otp_phone")

    if not phone:
        return redirect("accounts:login")

    if request.method == "POST":
        form = OTPVerificationForm(request.POST)

        if form.is_valid():
            code = form.cleaned_data["code"]

            if verify_otp(phone, code):

                user = CustomUser.objects.filter(
                    phone=phone
                ).first()

                if user is None:
                    user = CustomUser.objects.create_user(
                        phone=phone
                    )

                if not user.is_active:
                    form.add_error(
                        None,
                        "حساب کاربری شما غیرفعال است."
                    )

                else:
                    login(request, user)

                    request.session.pop("otp_phone", None)

                    return redirect("home")

            else:
                form.add_error(
                    "code",
                    "کد تأیید اشتباه است یا منقضی شده است."
                )

    else:
        form = OTPVerificationForm()

    return render(
        request,
        "accounts/verify_otp.html",
        {
            "form": form,
            "phone": phone,
        },
    )


def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("accounts:login")

    return redirect("home")


@login_required
def profile_view(request):
    phone = request.user.phone

    return render(
        request,
        "accounts/profile.html",
        {"phone": phone}
    )