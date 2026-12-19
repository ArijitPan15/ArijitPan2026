"""Compute elapsed seconds from monotonic timestamps."""

def elapsed(start, end):
    """Return the nonnegative elapsed interval.

    >>> elapsed(12.0, 14.5)
    2.5
    >>> elapsed(14, 12)
    Traceback (most recent call last):
    ...
    ValueError: end precedes start
    """
    if end < start:
        raise ValueError("end precedes start")
    return end - start


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
