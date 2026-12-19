"""Answer many range-sum queries in constant time after preprocessing."""

class RangeSum:
    """Sum a half-open range [start, stop).

    >>> totals = RangeSum([2, 5, 3, 9])
    >>> totals.query(1, 3)
    8
    >>> totals.query(0, 4)
    19
    >>> totals.query(2, 2)
    0
    """
    def __init__(self, values):
        self.prefix = [0]
        for value in values:
            self.prefix.append(self.prefix[-1] + value)

    def query(self, start, stop):
        if not 0 <= start <= stop < len(self.prefix):
            raise ValueError("invalid range")
        return self.prefix[stop] - self.prefix[start]


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
