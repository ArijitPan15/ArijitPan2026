"""Maintain a bounded heap to retrieve k smallest values."""

import heapq

def k_smallest(values, k):
    if k < 0:
        raise ValueError("negative k")
    return heapq.nsmallest(k, values)


def test():
    assert k_smallest([8,2,4,1,3],3) == [1,2,3]
    assert k_smallest([5],0) == []


if __name__ == "__main__":
    test()
