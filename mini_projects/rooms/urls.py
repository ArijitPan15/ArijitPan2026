from django.urls import path

from . import views

app_name = "rooms"
urlpatterns = [
    path("", views.index, name="index"),
    path("<int:pk>/cancel/", views.cancel, name="cancel"),
]
