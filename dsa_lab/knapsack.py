"""Solve a 0/1 knapsack using descending capacity updates."""

def knapsack(items,capacity):
    if capacity<0 or any(weight<=0 for weight,_ in items):
        raise ValueError("invalid weight or capacity")
    dp=[0]*(capacity+1)
    for weight,value in items:
        for c in range(capacity,weight-1,-1):
            dp[c]=max(dp[c],dp[c-weight]+value)
    return dp[capacity]


def test():
    assert knapsack([(2,3),(3,4),(4,8)],5)==8
    assert knapsack([],5)==0


if __name__ == "__main__":
    test()
