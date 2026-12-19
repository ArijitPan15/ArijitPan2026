from tickets.http.errors import ApiError
from tickets.models import Ticket

S = Ticket.Status
STAFF_TRANSITIONS = {
    S.OPEN: {S.IN_PROGRESS, S.CLOSED},
    S.IN_PROGRESS: {S.OPEN, S.RESOLVED},
    S.RESOLVED: {S.IN_PROGRESS, S.CLOSED},
    S.CLOSED: set(),
}
REPORTER_TRANSITIONS = {
    S.OPEN: {S.CLOSED},
    S.IN_PROGRESS: set(),
    S.RESOLVED: {S.CLOSED},
    S.CLOSED: set(),
}

def validate_transition(user, current, target):
    mapping = STAFF_TRANSITIONS if user.is_staff else REPORTER_TRANSITIONS
    if target not in mapping[current]:
        raise ApiError(409, "invalid_transition", f"Cannot transition from {current} to {target}.")
