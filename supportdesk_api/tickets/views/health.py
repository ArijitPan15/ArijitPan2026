from django.db import DatabaseError, connection
from django.http import JsonResponse
from tickets.http.errors import endpoint, error_response

@endpoint("GET", authenticated=False)
def health(request):
    return JsonResponse({"status": "ok"})

@endpoint("GET", authenticated=False)
def ready(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except DatabaseError:
        return error_response(503, "database_unavailable", "Database is not ready.")
    return JsonResponse({"status": "ready"})
