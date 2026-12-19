from .errors import ApiError

def _number(query, key, default, minimum, maximum):
    try:
        value = int(query.get(key, default))
    except (TypeError, ValueError):
        raise ApiError(400, "invalid_pagination", f"Invalid {key}.") from None
    if not minimum <= value <= maximum:
        raise ApiError(400, "invalid_pagination", f"{key} is out of range.")
    return value

def paginate(queryset, query, serialize):
    limit = _number(query, "limit", 20, 1, 100)
    offset = _number(query, "offset", 0, 0, 1000000)
    total = queryset.count()
    return {
        "count": total, "limit": limit, "offset": offset,
        "next_offset": offset + limit if offset + limit < total else None,
        "results": [serialize(record) for record in queryset[offset:offset + limit]],
    }
