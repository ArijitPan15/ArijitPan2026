"""Schedule work by priority and preserve insertion order for equal priorities."""

import heapq
from itertools import count

class JobQueue:
    """Lower numeric values run first.

    >>> queue = JobQueue()
    >>> queue.push(5, "normal")
    >>> queue.push(1, "first")
    >>> queue.push(1, "second")
    >>> [queue.pop(), queue.pop(), queue.pop()]
    ['first', 'second', 'normal']
    """
    def __init__(self):
        self.jobs = []
        self.sequence = count()

    def push(self, priority, job):
        heapq.heappush(self.jobs, (priority, next(self.sequence), job))

    def pop(self):
        return heapq.heappop(self.jobs)[2]


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
