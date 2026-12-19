"""Build a heap and extract the minimum until empty."""

import heapq

def heap_sort(values):
    heap=list(values)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]


def test():
    assert heap_sort([4,2,-1,2])==[-1,2,2,4]
    assert heap_sort([])==[]


if __name__ == "__main__":
    test()
