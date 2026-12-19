"""Calculate vector cosine similarity for a recommendation example."""

from math import sqrt

def cosine(a, b):
    """Return similarity; reject vectors with undefined cosine.

    >>> cosine([1, 0], [0, 1])
    0.0
    >>> cosine([2, 0], [1, 0])
    1.0
    >>> cosine([0], [1])
    Traceback (most recent call last):
    ...
    ValueError: zero-length vector
    """
    if len(a) != len(b):
        raise ValueError("vectors must share dimension")
    norm = sqrt(sum(x*x for x in a) * sum(y*y for y in b))
    if norm == 0:
        raise ValueError("zero-length vector")
    return sum(x*y for x, y in zip(a, b)) / norm


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
