"""Serialize only explicitly public fields from a database-like record."""

def public_fields(record, allowed):
    """Project a mapping without modifying its original contents.

    >>> public_fields({"id": 1, "email": "x", "password_hash": "hidden"}, ["id", "email"])
    {'id': 1, 'email': 'x'}
    >>> public_fields({"id": 1}, ["missing"])
    {}
    """
    return {key: record[key] for key in allowed if key in record}


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
