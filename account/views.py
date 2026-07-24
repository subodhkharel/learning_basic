from django.shortcuts import render, redirect
from django.contrib import auth
from .forms import RegisterForm, LoginForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()
    context = {
        "form": form,
    }

    return render(request, "accounts/register.html", context)


def login(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data.get("user")
            auth.login(request, user)
            return redirect("home")
    else:
        form = LoginForm()
    context = {
        "form": form,
    }

    return render(request, "accounts/login.html", context)
