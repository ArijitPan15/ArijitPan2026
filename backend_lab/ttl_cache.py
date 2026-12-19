"""Build a deterministic expiring key-value cache."""

class TTLCache:
    """A small single-threaded cache; supply a monotonic clock.

    >>> clock = [0]
    >>> cache = TTLCache(lambda: clock[0])
    >>> cache.set("key", 42, 5)
    >>> cache.get("key")
    42
    >>> clock[0] = 5
    >>> cache.get("key", "missing")
    'missing'
    """
    def __init__(self, clock):
        self.clock = clock
        self.values = {}

    def set(self, key, value, ttl):
        if ttl <= 0:
            raise ValueError("ttl must be positive")
        self.values[key] = (value, self.clock() + ttl)

    def get(self, key, default=None):
        item = self.values.get(key)
        if item is None:
            return default
        value, expires = item
        if self.clock() >= expires:
            del self.values[key]
            return default
        return value


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
