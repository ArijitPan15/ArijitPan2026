from functools import wraps

from django.core.exceptions import RequestDataTooBig
from django.http import JsonResponse

class ApiError(Exception):
    def __init__(self, status, code, message):
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message

def error_response(status, code, message):
    return JsonResponse({"error": {"code": code, "message": message}}, status=status)

def endpoint(*methods, authenticated=True):
    def decorate(function):
        @wraps(function)
        def wrapper(request, *args, **kwargs):
            if request.method not in methods:
                response = error_response(405, "method_not_allowed", "Method not allowed.")
                response["Allow"] = ", ".join(methods)
                return response
            if authenticated and not request.user.is_authenticated:
                return error_response(401, "authentication_required", "Sign in first.")
            try:
                return function(request, *args, **kwargs)
            except ApiError as error:
                return error_response(error.status, error.code, error.message)
            except RequestDataTooBig:
                return error_response(413, "body_too_large", "Request body exceeds the allowed size.")
        return wrapper
    return decorate
