from django.contrib.auth import get_user_model
from django.db import transaction
from tickets.http.errors import ApiError
from tickets.http.input import choice_field, positive_id, text_field
from tickets.models import AuditEvent, Ticket
from .access import get_visible_ticket, require_editable, require_staff
from .audit import record_event
from .workflow import validate_transition

FIELDS = {"title", "description", "priority"}

def _validated_fields(data, *, creating=False):
    result = {}
    if creating or "title" in data:
        result["title"] = text_field(data.get("title"), "title", 160)
    if creating or "description" in data:
        result["description"] = text_field(data.get("description"), "description", 4000)
    if creating or "priority" in data:
        result["priority"] = choice_field(data.get("priority", Ticket.Priority.NORMAL), "priority", Ticket.Priority.values)
    return result

@transaction.atomic
def create_ticket(user, data):
    ticket = Ticket.objects.create(reporter=user, **_validated_fields(data, creating=True))
    record_event(ticket, user, AuditEvent.Action.CREATED)
    return ticket

@transaction.atomic
def update_ticket(user, pk, data):
    ticket = get_visible_ticket(user, pk, lock=True)
    require_editable(user, ticket)
    fields = _validated_fields(data)
    if not fields:
        raise ApiError(400, "empty_update", "Provide at least one field.")
    changes = {}
    for field, value in fields.items():
        if getattr(ticket, field) != value:
            changes[field] = {"from": getattr(ticket, field), "to": value}
            setattr(ticket, field, value)
    if changes:
        ticket.save(update_fields=[*changes, "updated_at"])
        # Record field names, not copies of private ticket descriptions.
        record_event(ticket, user, AuditEvent.Action.UPDATED, {"fields": sorted(changes)})
    return ticket

@transaction.atomic
def transition_ticket(user, pk, data):
    ticket = get_visible_ticket(user, pk, lock=True)
    target = choice_field(data.get("status"), "status", Ticket.Status.values)
    validate_transition(user, ticket.status, target)
    previous = ticket.status
    ticket.status = target
    ticket.save(update_fields=["status", "updated_at"])
    record_event(ticket, user, AuditEvent.Action.TRANSITIONED, {"from": previous, "to": target})
    return ticket

@transaction.atomic
def assign_ticket(user, pk, data):
    require_staff(user)
    ticket = get_visible_ticket(user, pk, lock=True)
    require_editable(user, ticket)
    if "assignee_id" not in data:
        raise ApiError(400, "invalid_field", "assignee_id is required.")
    assignee_id = data["assignee_id"]
    if assignee_id is not None:
        assignee_id = positive_id(assignee_id, "assignee_id")
        if not get_user_model().objects.filter(pk=assignee_id, is_staff=True, is_active=True).exists():
            raise ApiError(400, "invalid_assignee", "Assignee must be active staff.")
    previous = ticket.assignee_id
    if previous != assignee_id:
        ticket.assignee_id = assignee_id
        ticket.save(update_fields=["assignee", "updated_at"])
        record_event(ticket, user, AuditEvent.Action.ASSIGNED, {"from": previous, "to": assignee_id})
    return ticket
