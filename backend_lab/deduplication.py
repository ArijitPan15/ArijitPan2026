"""Preserve input order while removing repeated hashable values."""

def unique(items):
    """Yield the first occurrence of each item.

    >>> list(unique([3, 1, 3, 2, 1]))
    [3, 1, 2]
    >>> list(unique([]))
    []
    """
    seen = set()
    for item in items:
        if item not in seen:
            seen.add(item)
            yield item


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
