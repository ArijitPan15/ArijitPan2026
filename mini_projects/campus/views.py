from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_http_methods, require_safe

from .dashboard import snapshot


@require_http_methods(["GET", "POST"])
def signup(request):
    if request.user.is_authenticated:
        return redirect("home")
    destination = request.POST.get("next", request.GET.get("next", ""))
    if not destination.startswith("/") or not url_has_allowed_host_and_scheme(
        destination, allowed_hosts=set()
    ):
        destination = ""
    form = UserCreationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        login(request, form.save())
        return redirect(destination or "home")
    return render(
        request, "registration/signup.html", {"form": form, "next": destination}
    )


@require_safe
def home(request):
    return render(request, "home.html", {"summary": snapshot(request.user)})
