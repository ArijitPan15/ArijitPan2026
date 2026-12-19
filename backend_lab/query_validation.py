"""Parse a bounded integer query parameter."""

def bounded_int(value, minimum, maximum):
    """Validate a string integer within an inclusive range.

    >>> bounded_int("25", 1, 100)
    25
    >>> bounded_int("101", 1, 100)
    Traceback (most recent call last):
    ...
    ValueError: value out of range
    """
    if minimum > maximum:
        raise ValueError("invalid bounds")
    try:
        result = int(value)
    except (TypeError, ValueError):
        raise ValueError("expected an integer") from None
    if not minimum <= result <= maximum:
        raise ValueError("value out of range")
    return result


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
