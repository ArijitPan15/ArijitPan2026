"""Kadane's algorithm finds the largest nonempty contiguous sum."""

def max_subarray(values):
    if not values:
        raise ValueError("expected nonempty values")
    best = current = values[0]
    for value in values[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


def test():
    assert max_subarray([-2,1,-3,4,-1,2,1,-5,4]) == 6
    assert max_subarray([-5,-2]) == -2


if __name__ == "__main__":
    test()
