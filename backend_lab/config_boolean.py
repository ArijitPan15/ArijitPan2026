"""Parse environment flag values explicitly instead of using bool(string)."""

def parse_bool(value):
    """Accept common true/false strings, rejecting typos.

    >>> parse_bool(" YES ")
    True
    >>> parse_bool("false")
    False
    >>> parse_bool("maybe")
    Traceback (most recent call last):
    ...
    ValueError: invalid boolean flag
    """
    normalized = value.strip().lower()
    if normalized in {"true", "yes", "1", "on"}:
        return True
    if normalized in {"false", "no", "0", "off"}:
        return False
    raise ValueError("invalid boolean flag")


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
