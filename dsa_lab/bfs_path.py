"""Find a minimum-edge path in an unweighted graph."""

from collections import deque

def bfs_path(graph,start,target):
    parent={start:None}
    queue=deque([start])
    while queue:
        vertex=queue.popleft()
        if vertex==target:
            path=[]
            while vertex is not None:
                path.append(vertex)
                vertex=parent[vertex]
            return path[::-1]
        for neighbor in graph.get(vertex,()):
            if neighbor not in parent:
                parent[neighbor]=vertex
                queue.append(neighbor)
    return None


def test():
    assert bfs_path({"A":["B","C"],"B":["D"],"C":["D"]},"A","D")==["A","B","D"]
    assert bfs_path({},"A","B") is None


if __name__ == "__main__":
    test()
