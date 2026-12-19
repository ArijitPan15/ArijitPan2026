"""Demonstrate a single-threaded bucket that refills at a configured rate."""

class TokenBucket:
    def __init__(self,capacity,rate,clock):
        if capacity<=0 or rate<=0:
            raise ValueError("invalid capacity/rate")
        self.capacity=capacity; self.rate=rate; self.clock=clock
        self.tokens=capacity; self.last=clock()
    def allow(self):
        now=self.clock()
        self.tokens=min(self.capacity,self.tokens+max(0,now-self.last)*self.rate)
        self.last=now
        if self.tokens<1:
            return False
        self.tokens-=1
        return True

def scenario():
    now=[0]
    bucket=TokenBucket(2,1,lambda:now[0])
    before=[bucket.allow() for _ in range(3)]
    now[0]=1
    return before,bucket.allow(),bucket.allow()


def test():
    assert scenario()==([True,True,False],True,False)


if __name__ == "__main__":
    test()
