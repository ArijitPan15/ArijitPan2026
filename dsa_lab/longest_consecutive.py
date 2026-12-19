"""Find the longest consecutive integer sequence using a set."""

def longest_consecutive(values):
    numbers = set(values)
    best = 0
    for start in numbers:
        if start - 1 not in numbers:
            end = start
            while end in numbers:
                end += 1
            best = max(best, end - start)
    return best


def test():
    assert longest_consecutive([100,4,200,1,3,2]) == 4
    assert longest_consecutive([]) == 0


if __name__ == "__main__":
    test()
