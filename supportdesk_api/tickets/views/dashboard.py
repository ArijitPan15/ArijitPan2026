from django.http import JsonResponse
from tickets.http.errors import endpoint
from tickets.services.dashboard import dashboard_counts

@endpoint("GET")
def summary(request):
    return JsonResponse(dashboard_counts(request.user))
