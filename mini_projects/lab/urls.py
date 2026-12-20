from django.urls import path

from .views import run

app_name = "lab"
urlpatterns = [
    path("", run, name="index"),
    path("<slug:slug>/", run, name="run"),
]
