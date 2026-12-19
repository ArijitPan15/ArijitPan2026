"""Calculate the linearly interpolated percentile of finite observations."""

from math import floor,ceil

def percentile(values,p):
    if not values or not 0<=p<=100:
        raise ValueError("invalid observations or percentile")
    ordered=sorted(values)
    index=(len(ordered)-1)*p/100
    lower,upper=floor(index),ceil(index)
    return ordered[lower]+(ordered[upper]-ordered[lower])*(index-lower)


def test():
    assert percentile([10,20,30,40],50)==25
    assert percentile([4,1,8],100)==8
    assert percentile([5],10)==5


if __name__ == "__main__":
    test()
