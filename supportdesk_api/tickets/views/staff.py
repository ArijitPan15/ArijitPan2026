from django.contrib.auth import get_user_model
from django.http import JsonResponse

from tickets.http.errors import ApiError, endpoint
from tickets.http.pagination import paginate
from tickets.serializers import user_data
from tickets.services.access import require_staff

@endpoint("GET")
def directory(request):
    require_staff(request.user)
    search = request.GET.get("search", "").strip()
    if len(search) > 100:
        raise ApiError(400, "invalid_field", "Search must not exceed 100 characters.")
    users = get_user_model().objects.filter(is_active=True, is_staff=True).order_by("username", "pk")
    if search:
        users = users.filter(username__icontains=search)
    return JsonResponse(paginate(users, request.GET, user_data))
