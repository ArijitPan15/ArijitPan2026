"""Relax directed edges and detect reachable negative cycles."""

def bellman_ford(vertices,edges,start):
    distance={vertex:float("inf") for vertex in vertices}
    if start not in distance:
        raise ValueError("unknown start")
    distance[start]=0
    for _ in range(len(vertices)-1):
        changed=False
        for a,b,w in edges:
            if distance[a]+w<distance[b]:
                distance[b]=distance[a]+w; changed=True
        if not changed:
            break
    if any(distance[a]+w<distance[b] for a,b,w in edges):
        raise ValueError("negative cycle")
    return distance


def test():
    assert bellman_ford([0,1,2],[(0,1,4),(0,2,5),(1,2,-2)],0)=={0:0,1:4,2:2}


if __name__ == "__main__":
    test()
