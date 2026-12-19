from django.contrib.auth import authenticate, login, logout
from django.middleware.csrf import get_token
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie

from tickets.http.errors import ApiError, endpoint
from tickets.http.input import read_json, text_field
from tickets.serializers import user_data

@ensure_csrf_cookie
@endpoint("GET", authenticated=False)
def csrf(request):
    return JsonResponse({"csrf_token": get_token(request)})

@endpoint("POST", authenticated=False)
def sign_in(request):
    data = read_json(request, {"username", "password"})
    username = text_field(data.get("username"), "username", 150)
    password = data.get("password")
    if not isinstance(password, str) or not password or len(password) > 4096:
        raise ApiError(400, "invalid_field", "Password is required.")
    user = authenticate(request, username=username, password=password)
    if user is None:
        raise ApiError(401, "invalid_credentials", "Invalid username or password.")
    login(request, user)
    return JsonResponse({"user": user_data(user), "csrf_token": get_token(request)})

@endpoint("POST")
def sign_out(request):
    logout(request)
    return JsonResponse({"message": "Signed out."})

@endpoint("GET")
def me(request):
    return JsonResponse({**user_data(request.user), "is_staff": request.user.is_staff})
