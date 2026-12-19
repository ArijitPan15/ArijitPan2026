"""Rotate a list right by k positions without modifying it."""

def rotate(values, k):
    if not values:
        return []
    k %= len(values)
    return values[-k:] + values[:-k] if k else values[:]


def test():
    assert rotate([1,2,3,4], 6) == [3,4,1,2]
    assert rotate([],4) == []
    assert rotate([1,2],0) == [1,2]


if __name__ == "__main__":
    test()
