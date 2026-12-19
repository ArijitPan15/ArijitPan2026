"""Locate a local peak using a binary-search slope decision."""

def peak_index(values):
    if not values:
        raise ValueError("empty sequence")
    low, high = 0, len(values)-1
    while low < high:
        mid = (low+high)//2
        if values[mid] < values[mid+1]:
            low = mid+1
        else:
            high = mid
    return low


def test():
    assert peak_index([1,3,5,4,2]) == 2
    assert peak_index([3,2,1]) == 0
    assert peak_index([1])==0


if __name__ == "__main__":
    test()
