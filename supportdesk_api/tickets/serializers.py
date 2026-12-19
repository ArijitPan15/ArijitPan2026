def user_data(user):
    if user is None:
        return None
    return {"id": user.pk, "username": user.get_username()}

def ticket_data(ticket):
    return {
        "id": ticket.pk, "title": ticket.title, "description": ticket.description,
        "status": ticket.status, "priority": ticket.priority,
        "reporter": user_data(ticket.reporter), "assignee": user_data(ticket.assignee),
        "created_at": ticket.created_at.isoformat(), "updated_at": ticket.updated_at.isoformat(),
    }

def comment_data(comment):
    return {
        "id": comment.pk, "ticket_id": comment.ticket_id, "author": user_data(comment.author),
        "body": comment.body, "created_at": comment.created_at.isoformat(),
    }

def audit_data(event):
    return {
        "id": event.pk, "ticket_id": event.ticket_id, "actor": user_data(event.actor),
        "action": event.action, "details": event.details, "created_at": event.created_at.isoformat(),
    }
