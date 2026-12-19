from django.db.models import Q
from tickets.http.errors import ApiError
from tickets.http.input import choice_field
from tickets.models import Ticket

ORDERS = {"newest": ("-created_at", "-pk"), "oldest": ("created_at", "pk"), "updated": ("-updated_at", "-pk")}

def filter_tickets(queryset, query, user):
    if "status" in query:
        queryset = queryset.filter(status=choice_field(query["status"], "status", Ticket.Status.values))
    if "priority" in query:
        queryset = queryset.filter(priority=choice_field(query["priority"], "priority", Ticket.Priority.values))
    search = query.get("search", "").strip()
    if len(search) > 100:
        raise ApiError(400, "invalid_field", "Search must not exceed 100 characters.")
    if search:
        queryset = queryset.filter(Q(title__icontains=search) | Q(description__icontains=search))
    if "assignee" in query:
        assignee = choice_field(query["assignee"], "assignee", {"me", "unassigned"})
        queryset = queryset.filter(assignee=user) if assignee == "me" else queryset.filter(assignee__isnull=True)
    order = choice_field(query.get("order", "newest"), "order", ORDERS)
    return queryset.order_by(*ORDERS[order])
