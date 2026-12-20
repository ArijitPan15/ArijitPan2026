from django.urls import path

from . import views

app_name = "applications"
urlpatterns = [
    path("", views.index, name="index"),
    path("<int:pk>/edit/", views.index, name="edit"),
    path("<int:pk>/remove/", views.remove, name="remove"),
]
