"""Merge and query disjoint sets with path compression and union by size."""

class DisjointSet:
    def __init__(self,n):
        self.parent=list(range(n)); self.size=[1]*n
    def find(self,x):
        while x!=self.parent[x]:
            self.parent[x]=self.parent[self.parent[x]]
            x=self.parent[x]
        return x
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a==b:
            return False
        if self.size[a]<self.size[b]:
            a,b=b,a
        self.parent[b]=a; self.size[a]+=self.size[b]
        return True


def test():
    assert (lambda d: d.union(0,1) and d.union(1,2) and d.find(0)==d.find(2) and not d.union(0,2))(DisjointSet(3))


if __name__ == "__main__":
    test()
