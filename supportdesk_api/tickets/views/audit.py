from django.http import JsonResponse
from tickets.http.errors import endpoint
from tickets.http.pagination import paginate
from tickets.serializers import audit_data
from tickets.services.access import get_visible_ticket

@endpoint("GET")
def history(request, pk):
    ticket = get_visible_ticket(request.user, pk)
    return JsonResponse(paginate(ticket.audit_events.select_related("actor").all(), request.GET, audit_data))
