from django.urls import path

from . import views

app_name = "recall"
urlpatterns = [
    path("", views.index, name="index"),
    path("<int:pk>/review/", views.review, name="review"),
    path("<int:pk>/remove/", views.remove, name="remove"),
]
