"""Demonstrate a fixed-window request count limiter."""

class FixedWindow:
    """Track one caller using an injected monotonic clock.

    >>> time = [0]
    >>> limiter = FixedWindow(2, 10, lambda: time[0])
    >>> [limiter.allow() for _ in range(3)]
    [True, True, False]
    >>> time[0] = 10
    >>> limiter.allow()
    True
    """
    def __init__(self, limit, interval, clock):
        if limit < 1 or interval <= 0:
            raise ValueError("limit and interval must be positive")
        self.limit = limit
        self.interval = interval
        self.clock = clock
        self.start = clock()
        self.used = 0

    def allow(self):
        now = self.clock()
        if now - self.start >= self.interval:
            self.start, self.used = now, 0
        if self.used >= self.limit:
            return False
        self.used += 1
        return True


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
