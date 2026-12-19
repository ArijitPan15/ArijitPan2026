"""Select a zero-based order statistic using three-way partitioning."""

def select(values, k):
    if not 0 <= k < len(values):
        raise ValueError("invalid rank")
    pool = list(values)
    while True:
        pivot = pool[len(pool)//2]
        low = [x for x in pool if x < pivot]
        high = [x for x in pool if x > pivot]
        equal = len(pool) - len(low) - len(high)
        if k < len(low):
            pool = low
        elif k < len(low) + equal:
            return pivot
        else:
            k -= len(low) + equal
            pool = high


def test():
    assert select([8,1,3,3,2],2) == 3
    assert select([4],0) == 4


if __name__ == "__main__":
    test()
