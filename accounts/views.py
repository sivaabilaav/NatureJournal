
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.csrf import ensure_csrf_cookie

from .forms import UserRegisterForm


# USER REGISTRATION
@ensure_csrf_cookie
def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your account has been created successfully! Please log in.'
            )

            return redirect('accounts:login')

    else:
        form = UserRegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# USER LOGIN USING EMAIL
def login_view(request):

    if request.user.is_authenticated:
        return redirect("home")

    login_error = False

    if request.method == "POST":

        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password")

        user = User.objects.filter(
            email__iexact=email
        ).first()

        if user is not None:

            authenticated_user = authenticate(
                request,
                username=user.username,
                password=password
            )

            if authenticated_user is not None:

                login(request, authenticated_user)

                messages.success(
                    request,
                    "Welcome back to Nature Journal!"
                )

                return redirect("home")

        login_error = True

    return render(
        request,
        "accounts/login.html",
        {"login_error": login_error}
    )


# USER LOGOUT
def logout_view(request):

    if request.method == "POST":

        logout(request)

        messages.success(
            request,
            "You have been logged out successfully!"
        )

    return redirect("home")
