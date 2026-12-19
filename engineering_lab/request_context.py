"""Attach scoped request metadata without leaking it to the next request."""

from contextvars import ContextVar
from contextlib import contextmanager
request_id=ContextVar("request_id",default=None)

@contextmanager
def request_scope(identifier):
    token=request_id.set(identifier)
    try:
        yield
    finally:
        request_id.reset(token)

def scenario():
    with request_scope("outer"):
        with request_scope("inner"):
            first=request_id.get()
        second=request_id.get()
    return first,second,request_id.get()


def test():
    assert scenario()==("inner","outer",None)


if __name__ == "__main__":
    test()
