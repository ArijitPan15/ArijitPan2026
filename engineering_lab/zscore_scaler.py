"""Fit mean and standard deviation using training data, then transform new data."""

from statistics import mean,pstdev

class ZScore:
    def __init__(self,training):
        if not training:
            raise ValueError("empty training data")
        self.mean=mean(training)
        self.scale=pstdev(training) or 1.0
    def transform(self,values):
        return [(value-self.mean)/self.scale for value in values]


def test():
    assert ZScore([1,3]).transform([1,2,3])==[-1.0,0.0,1.0]
    assert ZScore([2,2]).transform([2])==[0.0]


if __name__ == "__main__":
    test()
