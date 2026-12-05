from django.urls import path

from . import views


app_name = "accounts"

urlpatterns = [
    path("login/", views.request_otp, name="login"),
    path("verify/", views.verify_otp_view, name="verify"),
    path("logout/", views.logout_view, name="logout"),
        path("profile/", views.profile_view, name="profile"),
]