"""Evict the least-recently-used key when bounded cache capacity is reached."""

from collections import OrderedDict

class LRU:
    """A single-threaded LRU cache.

    >>> cache = LRU(2)
    >>> cache.put("a", 1)
    >>> cache.put("b", 2)
    >>> cache.get("a")
    1
    >>> cache.put("c", 3)
    >>> cache.get("b", "missing")
    'missing'
    """
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key, default=None):
        if key not in self.data:
            return default
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
