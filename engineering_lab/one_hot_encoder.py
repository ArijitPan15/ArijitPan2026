"""Fit a vocabulary and encode values with an explicit unknown-category policy."""

class OneHot:
    def __init__(self,values):
        self.labels=list(dict.fromkeys(values))
        self.positions={label:index for index,label in enumerate(self.labels)}
    def encode(self,value):
        output=[0]*len(self.labels)
        if value in self.positions:
            output[self.positions[value]]=1
        return output


def test():
    assert OneHot(["red","blue","red"]).encode("blue")==[0,1]
    assert OneHot(["red","blue"]).encode("green")==[0,0]


if __name__ == "__main__":
    test()
