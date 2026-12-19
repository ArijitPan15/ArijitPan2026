from django.db import transaction
from tickets.http.errors import ApiError
from tickets.http.input import text_field
from tickets.models import AuditEvent, Comment, Ticket
from .access import get_visible_ticket
from .audit import record_event

@transaction.atomic
def add_comment(user, pk, data):
    ticket = get_visible_ticket(user, pk, lock=True)
    if ticket.status == Ticket.Status.CLOSED:
        raise ApiError(409, "closed_ticket", "Closed tickets cannot receive comments.")
    body = text_field(data.get("body"), "body", 2000)
    comment = Comment.objects.create(ticket=ticket, author=user, body=body)
    record_event(ticket, user, AuditEvent.Action.COMMENTED, {"comment_id": comment.pk})
    return comment
