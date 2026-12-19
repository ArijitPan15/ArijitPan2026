"""Process large iterables in bounded-size batches."""

from itertools import islice

def batches(items, size):
    """Yield nonempty tuples of at most size elements.

    >>> list(batches(range(5), 2))
    [(0, 1), (2, 3), (4,)]
    >>> list(batches([], 2))
    []
    >>> list(batches(range(2), 0))
    Traceback (most recent call last):
    ...
    ValueError: size must be positive
    """
    if size < 1:
        raise ValueError("size must be positive")
    it = iter(items)
    while (batch := tuple(islice(it, size))):
        yield batch


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
