"""Maintain a decreasing deque for maximum values over fixed-size windows."""

from collections import deque

def sliding_maximum(values,k):
    if not 1<=k<=len(values):
        raise ValueError("invalid window")
    queue=deque()
    result=[]
    for i,value in enumerate(values):
        while queue and queue[0]<=i-k:
            queue.popleft()
        while queue and values[queue[-1]]<=value:
            queue.pop()
        queue.append(i)
        if i>=k-1:
            result.append(values[queue[0]])
    return result


def test():
    assert sliding_maximum([1,3,-1,-3,5,3,6,7],3)==[3,3,5,5,6,7]


if __name__ == "__main__":
    test()
