from django.http import JsonResponse
from tickets.http.errors import endpoint
from tickets.http.input import read_json
from tickets.http.pagination import paginate
from tickets.serializers import comment_data
from tickets.services.access import get_visible_ticket
from tickets.services.comments import add_comment

@endpoint("GET", "POST")
def collection(request, pk):
    if request.method == "GET":
        ticket = get_visible_ticket(request.user, pk)
        return JsonResponse(paginate(ticket.comments.select_related("author").all(), request.GET, comment_data))
    comment = add_comment(request.user, pk, read_json(request, {"body"}))
    return JsonResponse(comment_data(comment), status=201)
