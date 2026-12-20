from django.contrib.auth import views as auth
from django.urls import include, path

from . import views

urlpatterns = [
    path("api/practice/", include("practice.api")),
    path("practice/", include("practice.urls")),
    path("lab/", include("lab.urls")),
    path("api/", include("lab.api")),
    path("api/", include("applications.api")),
    path("rooms/", include("rooms.urls")),
    path("recall/", include("recall.urls")),
    path("spending/", include("spending.urls")),
    path("applications/", include("applications.urls")),
    path("", views.home, name="home"),
    path("join/", views.signup, name="join"),
    path(
        "login/", auth.LoginView.as_view(redirect_authenticated_user=True), name="login"
    ),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
]
