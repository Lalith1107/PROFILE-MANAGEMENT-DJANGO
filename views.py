from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import LoginForm, UserRegistrationForm
from django.contrib.auth.models import User


# ---------------------------
# Login View
# ---------------------------
def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data["username"]
            password = form.cleaned_data["password"]

            user = authenticate(request, username=username, password=password)

            if user is None:
                messages.error(request, "Invalid username or password")
                return redirect("login")

            login(request, user)

            # ✅ ONLY superuser goes to admin
            if user.is_superuser:
                return redirect("/admin/")

            # ✅ Role-based redirect
            profile = getattr(user, "profile", None)

            if profile is None:
                messages.error(request, "No role assigned")
                return redirect("login")

            if profile.role == "employee":
                return redirect("employee_dashboard")

            if profile.role == "team_lead":
                return redirect("teamlead_dashboard")

            messages.error(request, "Invalid role")
            return redirect("login")

    else:
        form = LoginForm()

    return render(request, "login.html", {"form": form})


# ---------------------------
# Logout View
# ---------------------------
def logout_view(request):
    logout(request)
    return redirect("login")


# ---------------------------
# Register View
# ---------------------------
def register_view(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])

            # 🔐 Always enforce normal user
            user.is_staff = False
            user.is_superuser = False
            user.save()

            role = form.cleaned_data["role"]

            # 🚫 Extra safety: block admin even if hacked
            if role == "admin":
                messages.error(request, "Admin accounts cannot be created here.")
                user.delete()
                return redirect("register")

            profile = user.profile
            profile.role = role
            profile.save()

            messages.success(request, "Account created successfully")
            return redirect("login")

    else:
        form = UserRegistrationForm()

    return render(request, "register.html", {"form": form})


# ---------------------------
# Employee Dashboard
# ---------------------------
@login_required
def employee_dashboard(request):
    if request.user.profile.role != "employee":
        return redirect("login")
    return render(request, "employee_dashboard.html")


# ---------------------------
# Team Lead Dashboard
# ---------------------------
@login_required
def teamlead_dashboard(request):
    if request.user.profile.role != "team_lead":
        return redirect("login")
    return render(request, "team_lead_dashboard.html")
