"""Move zeros to the end while retaining nonzero order."""

def move_zeros(values):
    nonzero = [value for value in values if value != 0]
    return nonzero + [0] * (len(values) - len(nonzero))


def test():
    assert move_zeros([0,1,0,3,2]) == [1,3,2,0,0]
    assert move_zeros([0,0]) == [0,0]


if __name__ == "__main__":
    test()
