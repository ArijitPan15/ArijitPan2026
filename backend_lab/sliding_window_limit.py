"""Implement a sliding-window limiter to avoid fixed-window boundary bursts."""

from collections import deque

class SlidingWindow:
    """Limit one caller to N requests per rolling interval.

    >>> time = [0]
    >>> limiter = SlidingWindow(2, 10, lambda: time[0])
    >>> limiter.allow()
    True
    >>> time[0] = 9
    >>> limiter.allow()
    True
    >>> time[0] = 10
    >>> limiter.allow()
    True
    >>> limiter.allow()
    False
    """
    def __init__(self, limit, interval, clock):
        if limit < 1 or interval <= 0:
            raise ValueError("invalid limit")
        self.limit, self.interval, self.clock = limit, interval, clock
        self.times = deque()

    def allow(self):
        now = self.clock()
        while self.times and now - self.times[0] >= self.interval:
            self.times.popleft()
        if len(self.times) >= self.limit:
            return False
        self.times.append(now)
        return True


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
