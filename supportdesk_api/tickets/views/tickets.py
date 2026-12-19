from django.http import JsonResponse
from tickets.http.errors import endpoint
from tickets.http.input import read_json
from tickets.http.pagination import paginate
from tickets.serializers import ticket_data
from tickets.services.access import get_visible_ticket, visible_tickets
from tickets.services.queries import filter_tickets
from tickets.services.tickets import FIELDS, assign_ticket, create_ticket, transition_ticket, update_ticket

@endpoint("GET", "POST")
def collection(request):
    if request.method == "GET":
        queryset = filter_tickets(visible_tickets(request.user), request.GET, request.user)
        return JsonResponse(paginate(queryset, request.GET, ticket_data))
    ticket = create_ticket(request.user, read_json(request, FIELDS))
    return JsonResponse(ticket_data(ticket), status=201)

@endpoint("GET", "PATCH")
def detail(request, pk):
    if request.method == "GET":
        ticket = get_visible_ticket(request.user, pk)
    else:
        ticket = update_ticket(request.user, pk, read_json(request, FIELDS))
    return JsonResponse(ticket_data(ticket))

@endpoint("POST")
def transition(request, pk):
    ticket = transition_ticket(request.user, pk, read_json(request, {"status"}))
    return JsonResponse(ticket_data(ticket))

@endpoint("POST")
def assignment(request, pk):
    ticket = assign_ticket(request.user, pk, read_json(request, {"assignee_id"}))
    return JsonResponse(ticket_data(ticket))
