"""Compute the minimum number of positive-denomination coins for a target."""

def coin_change(coins,amount):
    if amount<0 or any(coin<=0 for coin in coins):
        raise ValueError("invalid amount or denomination")
    dp=[0]+[amount+1]*amount
    for value in range(1,amount+1):
        for coin in coins:
            if coin<=value:
                dp[value]=min(dp[value],dp[value-coin]+1)
    return dp[amount] if dp[amount]<=amount else -1


def test():
    assert coin_change([1,2,5],11)==3
    assert coin_change([2],3)==-1
    assert coin_change([],0)==0


if __name__ == "__main__":
    test()
