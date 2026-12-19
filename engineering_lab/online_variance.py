"""Use Welford's method for numerical stability when updating sample variance."""

class OnlineVariance:
    def __init__(self):
        self.count=0
        self.mean=0.0
        self.m2=0.0
    def add(self,value):
        self.count+=1
        delta=value-self.mean
        self.mean+=delta/self.count
        self.m2+=delta*(value-self.mean)
    def variance(self):
        if self.count<2:
            raise ValueError("two samples required")
        return self.m2/(self.count-1)
def scenario():
    stats=OnlineVariance()
    for value in [2,4,6]:
        stats.add(value)
    return stats.mean,stats.variance()


def test():
    assert scenario()==(4.0,4.0)


if __name__ == "__main__":
    test()
