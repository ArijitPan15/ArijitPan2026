"""Traverse reachable vertices using an explicit stack."""

def dfs(graph,start):
    stack=[start]
    visited=set()
    output=[]
    while stack:
        vertex=stack.pop()
        if vertex in visited:
            continue
        visited.add(vertex)
        output.append(vertex)
        stack.extend(reversed(graph.get(vertex,[])))
    return output


def test():
    assert dfs({1:[2,3],2:[1,4]},1)==[1,2,4,3]
    assert dfs({},1)==[1]


if __name__ == "__main__":
    test()
