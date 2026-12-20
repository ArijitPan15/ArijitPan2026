from django.urls import path

from . import views

app_name = "spending"
urlpatterns = [
    path("", views.index, name="index"),
    path("statement.csv", views.statement, name="statement"),
    path("<int:pk>/remove/", views.remove, name="remove"),
]
