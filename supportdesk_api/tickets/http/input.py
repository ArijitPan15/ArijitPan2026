import json
from .errors import ApiError

def read_json(request, allowed):
    if request.content_type != "application/json":
        raise ApiError(415, "unsupported_media_type", "Use application/json.")
    try:
        value = json.loads(request.body)
    except (UnicodeDecodeError, ValueError):
        raise ApiError(400, "invalid_json", "Malformed JSON.") from None
    if not isinstance(value, dict):
        raise ApiError(400, "invalid_json", "Expected a JSON object.")
    unknown = set(value) - set(allowed)
    if unknown:
        raise ApiError(400, "unknown_field", "Unsupported fields: " + ", ".join(sorted(unknown)))
    return value

def text_field(value, name, limit):
    if not isinstance(value, str) or not value.strip():
        raise ApiError(400, "invalid_field", f"{name} is required.")
    value = value.strip()
    if len(value) > limit:
        raise ApiError(400, "invalid_field", f"{name} must not exceed {limit} characters.")
    return value

def choice_field(value, name, options):
    if not isinstance(value, str) or value not in options:
        raise ApiError(400, "invalid_field", f"Invalid {name}.")
    return value

def positive_id(value, name):
    if type(value) is not int or not 0 < value <= 2**63 - 1:
        raise ApiError(400, "invalid_field", f"{name} must be a positive integer.")
    return value
