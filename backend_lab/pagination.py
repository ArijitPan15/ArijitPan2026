"""Paginate an in-memory result set with an explicit page contract."""

def paginate(items, page, size):
    """Return a page and whether another page exists.

    >>> paginate(range(5), 2, 2)
    ([2, 3], True)
    >>> paginate([], 1, 2)
    ([], False)
    >>> paginate([1], 0, 2)
    Traceback (most recent call last):
    ...
    ValueError: page and size must be positive
    """
    if page < 1 or size < 1:
        raise ValueError("page and size must be positive")
    start = (page - 1) * size
    window = list(items[start:start + size + 1])
    return window[:size], len(window) > size


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
