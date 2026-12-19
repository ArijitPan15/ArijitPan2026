"""Track minimum and maximum products because negatives reverse sign."""

def max_product(values):
    if not values:
        raise ValueError("expected nonempty values")
    low = high = best = values[0]
    for value in values[1:]:
        candidates = (value, low * value, high * value)
        low, high = min(candidates), max(candidates)
        best = max(best, high)
    return best


def test():
    assert max_product([2,3,-2,4]) == 6
    assert max_product([-2,3,-4]) == 24


if __name__ == "__main__":
    test()
