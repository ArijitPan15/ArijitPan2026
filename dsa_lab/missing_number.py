"""Find the one missing number from 0 through n using XOR."""

def missing(values):
    result = len(values)
    for index, value in enumerate(values):
        result ^= index ^ value
    return result


def test():
    assert missing([3,0,1]) == 2
    assert missing([]) == 0
    assert missing([0,1]) == 2


if __name__ == "__main__":
    test()
