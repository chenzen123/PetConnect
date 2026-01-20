from django.urls import path
from .views import *

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("signup/", UserSignupView.as_view(), name="user_signup"),
    path("staff/signup/", StaffSignupView.as_view(), name="staff_signup"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
