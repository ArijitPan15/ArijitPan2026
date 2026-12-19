"""Find two distinct indices with values summing to a target."""

def two_sum(values, target):
    seen = {}
    for i, value in enumerate(values):
        if target - value in seen:
            return seen[target - value], i
        seen[value] = i
    return None


def test():
    assert two_sum([4, 7, 2, 9], 11) == (0, 1)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([1], 2) is None


if __name__ == "__main__":
    test()
