"""Record durations via a context manager even when the operation raises."""

from contextlib import contextmanager

@contextmanager
def timed(clock,record):
    start=clock()
    try:
        yield
    finally:
        record(clock()-start)

def scenario():
    ticks=iter([1.0,3.5])
    results=[]
    try:
        with timed(lambda:next(ticks),results.append):
            raise RuntimeError("failed")
    except RuntimeError:
        pass
    return results


def test():
    assert scenario()==[2.5]


if __name__ == "__main__":
    test()
