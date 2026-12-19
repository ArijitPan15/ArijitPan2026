"""Count connected components of an undirected adjacency mapping."""

def components(graph):
    seen=set()
    sets=[]
    for vertex in graph:
        if vertex in seen:
            continue
        stack=[vertex]
        group=set()
        while stack:
            node=stack.pop()
            if node in seen:
                continue
            seen.add(node); group.add(node)
            stack.extend(graph.get(node,()))
        sets.append(group)
    return sets


def test():
    assert components({1:[2],2:[1],3:[]})==[{1,2},{3}]
    assert components({})==[]


if __name__ == "__main__":
    test()
