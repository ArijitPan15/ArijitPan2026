"""Two-color an undirected graph and detect odd cycles."""

from collections import deque

def is_bipartite(graph):
    colors={}
    for vertex in graph:
        if vertex in colors:
            continue
        colors[vertex]=0
        queue=deque([vertex])
        while queue:
            node=queue.popleft()
            for neighbor in graph.get(node,()):
                if neighbor not in colors:
                    colors[neighbor]=1-colors[node]
                    queue.append(neighbor)
                elif colors[neighbor]==colors[node]:
                    return False
    return True


def test():
    assert is_bipartite({0:[1],1:[0,2],2:[1]})
    assert not is_bipartite({0:[1,2],1:[0,2],2:[0,1]})


if __name__ == "__main__":
    test()
