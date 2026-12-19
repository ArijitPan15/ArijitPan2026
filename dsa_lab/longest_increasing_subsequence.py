"""Find strictly increasing subsequence length using binary-search tails."""

from bisect import bisect_left

def lis(values):
    tails=[]
    for value in values:
        index=bisect_left(tails,value)
        if index==len(tails):
            tails.append(value)
        else:
            tails[index]=value
    return len(tails)


def test():
    assert lis([10,9,2,5,3,7,101,18])==4
    assert lis([2,2,2])==1


if __name__ == "__main__":
    test()
