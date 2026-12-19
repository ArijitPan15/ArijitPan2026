from tickets.http.errors import error_response

def csrf_failure(request, reason=""):
    return error_response(403, "csrf_failed", "Missing or invalid CSRF token.")
