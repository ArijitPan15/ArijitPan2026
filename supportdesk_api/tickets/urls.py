from django.urls import path
from .views import auth, tickets, comments, audit, dashboard, health, metadata, staff

urlpatterns = [
    path("health/", health.health, name="health"),
    path("ready/", health.ready, name="ready"),
    path("auth/csrf/", auth.csrf, name="csrf"),
    path("auth/login/", auth.sign_in, name="login"),
    path("auth/logout/", auth.sign_out, name="logout"),
    path("auth/me/", auth.me, name="me"),
    path("tickets/", tickets.collection, name="ticket-list"),
    path("tickets/<int:pk>/", tickets.detail, name="ticket-detail"),
    path("tickets/<int:pk>/transition/", tickets.transition, name="ticket-transition"),
    path("tickets/<int:pk>/assignment/", tickets.assignment, name="ticket-assignment"),
    path("tickets/<int:pk>/comments/", comments.collection, name="comment-list"),
    path("tickets/<int:pk>/audit/", audit.history, name="ticket-audit"),
    path("dashboard/", dashboard.summary, name="dashboard"),
    path("metadata/", metadata.choices, name="metadata"),
    path("tickets/<int:pk>/actions/", metadata.actions, name="ticket-actions"),
    path("staff/", staff.directory, name="staff-directory"),
]
