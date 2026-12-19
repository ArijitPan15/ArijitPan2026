"""Paginate sorted integer keys without relying on row offsets."""

from bisect import bisect_right

def page_after(keys, cursor=None, size=10):
    """Return a page and a continuation key, if more rows remain.

    >>> page_after([10, 20, 30], 10, 1)
    ([20], 20)
    >>> page_after([10, 20, 30], 20, 2)
    ([30], None)
    """
    if size < 1:
        raise ValueError("size must be positive")
    start = 0 if cursor is None else bisect_right(keys, cursor)
    page = keys[start:start+size]
    return page, page[-1] if page and start+size < len(keys) else None


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
