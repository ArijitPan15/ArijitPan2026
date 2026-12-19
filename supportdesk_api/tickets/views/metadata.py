from django.http import JsonResponse

from tickets.http.errors import endpoint
from tickets.models import Ticket
from tickets.services.access import get_visible_ticket
from tickets.services.workflow import STAFF_TRANSITIONS, REPORTER_TRANSITIONS

@endpoint("GET")
def choices(request):
    return JsonResponse({
        "statuses": [{"value": value, "label": label} for value, label in Ticket.Status.choices],
        "priorities": [{"value": value, "label": label} for value, label in Ticket.Priority.choices],
    })

@endpoint("GET")
def actions(request, pk):
    ticket = get_visible_ticket(request.user, pk)
    staff = request.user.is_staff
    closed = ticket.status == Ticket.Status.CLOSED
    transitions = STAFF_TRANSITIONS if staff else REPORTER_TRANSITIONS
    return JsonResponse({
        "can_edit": not closed and (staff or ticket.status == Ticket.Status.OPEN),
        "can_assign": staff and not closed,
        "can_comment": not closed,
        "transitions": sorted(transitions[ticket.status]),
    })
