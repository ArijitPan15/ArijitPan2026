"""Track the k largest values using a min-heap."""

import heapq

def kth_largest(values, k):
    if not 1 <= k <= len(values):
        raise ValueError("invalid k")
    heap = []
    for value in values:
        heapq.heappush(heap, value)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


def test():
    assert kth_largest([3,2,1,5,6,4],2) == 5
    assert kth_largest([2,2,1],2) == 2


if __name__ == "__main__":
    test()
