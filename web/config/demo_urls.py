import secrets
from django.contrib.auth import get_user_model, login, logout
from django.shortcuts import redirect, render
from django.urls import include, path
from django.views.decorators.http import require_http_methods
from .views import home

@require_http_methods(["GET", "POST"])
def guest(request):
    if request.user.is_authenticated:
        return redirect("exchange:exchange_trade")
    if request.method == "GET":
        return render(request, "guest.html")
    name = "guest_" + secrets.token_hex(8)
    user = get_user_model().objects.create_user(username=name, email=name+"@example.invalid")
    login(request, user)
    return redirect("exchange:exchange_trade")

def leave(request):
    logout(request)
    return redirect("home")

urlpatterns = [
    path("", home, name="home"),
    path("account/login/", guest, name="login"),
    path("account/signup/", guest, name="signUp"),
    path("account/logout/", leave, name="logout"),
    path("account/profile/", guest),
    path("account/", include("account.urls")),
    path("", include("exchange.urls")),
]
