"""Select minimum-weight forest edges without introducing cycles."""

def kruskal(n,edges):
    parent=list(range(n))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    selected=[]
    for weight,a,b in sorted(edges):
        ra,rb=find(a),find(b)
        if ra!=rb:
            parent[rb]=ra
            selected.append((weight,a,b))
    return selected


def test():
    assert kruskal(3,[(5,0,2),(1,0,1),(2,1,2)])==[(1,0,1),(2,1,2)]
    assert kruskal(2,[])==[]


if __name__ == "__main__":
    test()
