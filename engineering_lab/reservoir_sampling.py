"""Sample k elements from a stream without retaining the full stream."""

from random import Random

def reservoir(iterable,k,rng):
    if k<0:
        raise ValueError("negative sample size")
    sample=[]
    for index,value in enumerate(iterable):
        if index<k:
            sample.append(value)
        else:
            chosen=rng.randrange(index+1)
            if chosen<k:
                sample[chosen]=value
    return sample


def test():
    assert len(reservoir(range(100),5,Random(42)))==5
    assert reservoir(range(2),5,Random(42))==[0,1]
    assert reservoir(range(10),0,Random(2))==[]


if __name__ == "__main__":
    test()
