"""Compute all-pairs shortest distances from a square weight matrix."""

def floyd_warshall(weights):
    n=len(weights)
    if any(len(row)!=n for row in weights):
        raise ValueError("expected square matrix")
    result=[list(row) for row in weights]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                result[i][j]=min(result[i][j],result[i][k]+result[k][j])
    if any(result[i][i]<0 for i in range(n)):
        raise ValueError("negative cycle")
    return result


def test():
    assert floyd_warshall([[0,3,9],[float("inf"),0,2],[float("inf"),float("inf"),0]])[0][2]==5


if __name__ == "__main__":
    test()
