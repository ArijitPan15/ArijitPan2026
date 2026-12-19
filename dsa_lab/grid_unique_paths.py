"""Count right-and-down paths through a grid without obstacles."""

def unique_paths(rows,columns):
    if rows<1 or columns<1:
        return 0
    dp=[1]*columns
    for _ in range(rows-1):
        for c in range(1,columns):
            dp[c]+=dp[c-1]
    return dp[-1]


def test():
    assert unique_paths(3,7)==28
    assert unique_paths(1,5)==1
    assert unique_paths(0,4)==0


if __name__ == "__main__":
    test()
