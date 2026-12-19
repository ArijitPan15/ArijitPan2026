"""Maintain a rolling average over a bounded observation window."""

from collections import deque

class MovingAverage:
    """Return the average of the latest N numeric values.

    >>> avg = MovingAverage(3)
    >>> [avg.add(value) for value in [2, 4, 6, 8]]
    [2.0, 3.0, 4.0, 6.0]
    """
    def __init__(self, size):
        if size < 1:
            raise ValueError("size must be positive")
        self.size = size
        self.values = deque()
        self.total = 0

    def add(self, value):
        if len(self.values) == self.size:
            self.total -= self.values.popleft()
        self.values.append(value)
        self.total += value
        return self.total / len(self.values)


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
