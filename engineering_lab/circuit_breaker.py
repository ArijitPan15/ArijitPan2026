"""Model closed, open, and single-probe states for sequential service calls."""

class CircuitOpen(Exception):
    pass

class Breaker:
    def __init__(self,threshold,cooldown,clock):
        if threshold<1 or cooldown<=0:
            raise ValueError("invalid breaker settings")
        self.threshold=threshold; self.cooldown=cooldown; self.clock=clock
        self.failures=0; self.opened=None
    def call(self,operation):
        probe=self.opened is not None
        if probe and self.clock()-self.opened<self.cooldown:
            raise CircuitOpen()
        try:
            result=operation()
        except Exception:
            self.failures+=1
            if probe or self.failures>=self.threshold:
                self.opened=self.clock()
            raise
        self.failures=0; self.opened=None
        return result

def scenario():
    now=[0]
    breaker=Breaker(1,5,lambda:now[0])
    def fail():
        raise ValueError("failure")
    try:
        breaker.call(fail)
    except ValueError:
        pass
    try:
        breaker.call(lambda:42)
    except CircuitOpen:
        blocked=True
    else:
        blocked=False
    now[0]=5
    return blocked,breaker.call(lambda:42)


def test():
    assert scenario()==(True,42)


if __name__ == "__main__":
    test()
