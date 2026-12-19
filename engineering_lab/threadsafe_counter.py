"""Protect shared mutable counters with a lock."""

from threading import Lock
from concurrent.futures import ThreadPoolExecutor

class Counter:
    def __init__(self):
        self.value=0
        self.lock=Lock()
    def increment(self):
        with self.lock:
            self.value+=1

def scenario():
    counter=Counter()
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(lambda _:counter.increment(),range(1000)))
    return counter.value


def test():
    assert scenario()==1000


if __name__ == "__main__":
    test()
