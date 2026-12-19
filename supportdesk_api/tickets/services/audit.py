from tickets.models import AuditEvent

def record_event(ticket, actor, action, details=None):
    return AuditEvent.objects.create(
        ticket=ticket, actor=actor, action=action, details=details or {},
    )
