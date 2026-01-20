from django.views import View
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import LoginForm, UserSignupForm, StaffSignupForm
from django.contrib.auth import get_user_model

User = get_user_model()


class LoginView(View):
    def get(self, request):
        return render(request, "registration/login.html")

    def post(self, request):
        email = request.POST.get("email")
        password = request.POST.get("password")
        print("POST METHOD HIT")
        print("EMAIL:", email)
        print("PASSWORD:", password)

        user = authenticate(request, email=email, password=password)
        print("AUTH USER:", user)

        if user is not None:
            login(request, user)
            print("LOGGED IN:", request.user)

            if user.role in ["admin", "shelter_admin"]:
                return redirect("staff_dashboard")

            return redirect("home")

        messages.error(request, "Invalid email or password")
        return render(request, "registration/login.html")

class UserSignupView(View):
    template_name = "registration/user_signup.html"

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        contact = request.POST.get("contact_number")
        address = request.POST.get("address")

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect("user_signup")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect("user_signup")

        User.objects.create_user(
            email=email,
            password=password1,
            full_name=full_name,
            role="adopter",
            contact_number=contact,
            address=address
        )

        messages.success(request, "Account created successfully")
        return redirect("login")



class StaffSignupView(View):
    template_name = "registration/staff_signup.html"

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        role = request.POST.get("role")
        contact = request.POST.get("contact_number")
        address = request.POST.get("address")

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect("staff_signup")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect("staff_signup")


        user = User.objects.create_user(
            email=email,
            password=password1,
            full_name=full_name,
            role=role,
            contact_number=contact,
            address=address,
            is_staff=True
        )

        messages.success(request, "Staff account created successfully")
        return redirect("login")


class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect("login")
