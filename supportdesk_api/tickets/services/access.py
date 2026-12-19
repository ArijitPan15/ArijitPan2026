from tickets.models import Ticket
from tickets.http.errors import ApiError

def visible_tickets(user):
    queryset = Ticket.objects.select_related("reporter", "assignee")
    if not user.is_staff:
        queryset = queryset.filter(reporter=user)
    return queryset

def get_visible_ticket(user, pk, *, lock=False):
    queryset = visible_tickets(user)
    if lock:
        queryset = queryset.select_for_update()
    try:
        return queryset.get(pk=pk)
    except Ticket.DoesNotExist:
        raise ApiError(404, "not_found", "Ticket not found.") from None

def require_staff(user):
    if not user.is_staff:
        raise ApiError(403, "permission_denied", "Staff access required.")

def require_editable(user, ticket):
    if ticket.status == Ticket.Status.CLOSED:
        raise ApiError(409, "closed_ticket", "Closed tickets cannot be edited.")
    if not user.is_staff and ticket.status != Ticket.Status.OPEN:
        raise ApiError(403, "permission_denied", "Reporters can edit open tickets only.")
