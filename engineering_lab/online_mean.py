"""Update a numeric mean without storing prior samples."""

class OnlineMean:
    def __init__(self):
        self.count=0
        self.mean=0.0
    def add(self,value):
        self.count+=1
        self.mean+=(value-self.mean)/self.count
        return self.mean
def scenario():
    mean=OnlineMean()
    return [mean.add(x) for x in [2,4,6,8]]


def test():
    assert scenario()==[2.0,3.0,4.0,5.0]


if __name__ == "__main__":
    test()
