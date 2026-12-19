"""Look up the leftmost position for a value in sorted data."""

def lower_bound(values, target):
    """Return the insertion index before any equal elements.

    >>> lower_bound([1, 3, 3, 5], 3)
    1
    >>> lower_bound([1, 3, 5], 8)
    3
    >>> lower_bound([], 4)
    0
    """
    low, high = 0, len(values)
    while low < high:
        middle = (low + high) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
