"""Split a dataset reproducibly without altering the original ordering."""

from random import Random

def split(values,test_size,seed):
    if not 0<=test_size<=len(values):
        raise ValueError("invalid test size")
    shuffled=list(values)
    Random(seed).shuffle(shuffled)
    return shuffled[test_size:],shuffled[:test_size]


def test():
    assert len(split(list(range(10)),3,42)[0])==7
    assert split(list(range(10)),3,42)==split(list(range(10)),3,42)
    assert set(split(range(10),3,42)[0]).isdisjoint(split(range(10),3,42)[1])


if __name__ == "__main__":
    test()
