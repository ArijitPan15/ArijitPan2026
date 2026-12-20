from django.urls import path

from . import views

app_name = "practice"
urlpatterns = [
    path("progress.csv", views.export_progress, name="export"),
    path("bookmark/<slug:key>/", views.bookmark, name="bookmark"),
    path("browse/", views.browse, name="browse"),
    path("", views.index, name="index"),
    path("solve/<slug:key>/", views.solve, name="solve"),
]
