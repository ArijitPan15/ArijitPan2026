"""Sort API results using an allowlist of supported fields."""

def sort_records(records, field, allowed, descending=False):
    """Return a sorted copy; unknown fields are rejected.

    >>> sort_records([{"id": 2}, {"id": 1}], "id", {"id"})
    [{'id': 1}, {'id': 2}]
    >>> sort_records([], "secret", {"id"})
    Traceback (most recent call last):
    ...
    ValueError: unsupported sort field
    """
    if field not in allowed:
        raise ValueError("unsupported sort field")
    return sorted(records, key=lambda record: record[field], reverse=descending)


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
