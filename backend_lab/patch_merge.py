"""Apply a PATCH-like update without accepting unknown fields."""

def apply_patch(record, changes, allowed):
    """Return a copy with exactly the supplied permitted changes.

    >>> apply_patch({"name": "old", "enabled": True}, {"enabled": False}, {"enabled"})
    {'name': 'old', 'enabled': False}
    >>> apply_patch({}, {"role": "admin"}, {"name"})
    Traceback (most recent call last):
    ...
    ValueError: unsupported fields: role
    """
    unknown = changes.keys() - allowed
    if unknown:
        raise ValueError("unsupported fields: " + ", ".join(sorted(unknown)))
    return {**record, **changes}


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
