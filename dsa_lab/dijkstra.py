"""Compute shortest distances in a graph with nonnegative edge weights."""

import heapq
from itertools import count

def dijkstra(graph,start):
    if any(weight<0 for edges in graph.values() for _,weight in edges):
        raise ValueError("negative edge")
    distances={start:0}
    seq=count()
    heap=[(0,next(seq),start)]
    while heap:
        distance,_,node=heapq.heappop(heap)
        if distance!=distances[node]:
            continue
        for neighbor,weight in graph.get(node,()):
            new=distance+weight
            if new<distances.get(neighbor,float("inf")):
                distances[neighbor]=new
                heapq.heappush(heap,(new,next(seq),neighbor))
    return distances


def test():
    assert dijkstra({"A":[("B",5),("C",1)],"C":[("B",2)]},"A")=={"A":0,"B":3,"C":1}


if __name__ == "__main__":
    test()
