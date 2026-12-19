from django.db.models import Count
from tickets.models import Ticket
from .access import visible_tickets

def dashboard_counts(user):
    queryset = visible_tickets(user)
    status = dict(queryset.values_list("status").annotate(total=Count("pk")).order_by())
    priority = dict(queryset.values_list("priority").annotate(total=Count("pk")).order_by())
    return {
        "total": queryset.count(),
        "by_status": {choice: status.get(choice, 0) for choice in Ticket.Status.values},
        "by_priority": {choice: priority.get(choice, 0) for choice in Ticket.Priority.values},
        "unassigned": queryset.filter(assignee__isnull=True).count(),
    }
