from django.urls import path

from . import notebook
from .views import run

app_name = "lab"
urlpatterns = [
    path("", run, name="index"),
    path("notebook/", notebook.index, name="notebook"),
    path("notebook/save/<slug:slug>/", notebook.save, name="save"),
    path("notebook/<int:pk>/", notebook.replay, name="replay"),
    path("notebook/<int:pk>/compare/", notebook.compare, name="compare"),
    path("notebook/<int:pk>/delete/", notebook.delete, name="delete"),
    path("<slug:slug>/", run, name="run"),
]
