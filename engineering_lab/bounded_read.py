"""Limit a binary stream read to an explicit byte budget."""

from io import BytesIO

def bounded_read(stream,limit):
    if limit<0:
        raise ValueError("negative limit")
    data=stream.read(limit+1)
    if len(data)>limit:
        raise ValueError("input exceeds limit")
    return data

def rejects():
    try:
        bounded_read(BytesIO(b"abcdef"),3)
    except ValueError:
        return True
    return False


def test():
    assert bounded_read(BytesIO(b"abc"),3)==b"abc"
    assert rejects()


if __name__ == "__main__":
    test()
