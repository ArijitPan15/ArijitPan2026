"""Normalize aware timestamps to UTC, rejecting ambiguous naive datetimes."""

from datetime import datetime, timezone

def to_utc(value):
    """Convert an ISO 8601 string with an offset to an aware UTC datetime.

    >>> to_utc("2026-01-01T05:30:00+05:30").isoformat()
    '2026-01-01T00:00:00+00:00'
    >>> to_utc("2026-01-01T05:30:00")
    Traceback (most recent call last):
    ...
    ValueError: explicit timezone required
    """
    parsed = datetime.fromisoformat(value)
    if parsed.utcoffset() is None:
        raise ValueError("explicit timezone required")
    return parsed.astimezone(timezone.utc)


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
