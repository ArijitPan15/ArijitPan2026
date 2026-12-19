"""Resolve a single simple HTTP byte range into an inclusive interval."""

def byte_range(header,length):
    if length<=0 or not header.startswith("bytes=") or "," in header:
        raise ValueError("invalid range")
    start,end=header[6:].split("-",1)
    if not start:
        suffix=int(end)
        if suffix<=0:
            raise ValueError("invalid suffix")
        return max(0,length-suffix),length-1
    first=int(start)
    last=min(int(end),length-1) if end else length-1
    if not 0<=first<=last:
        raise ValueError("unsatisfiable range")
    return first,last


def test():
    assert byte_range("bytes=2-5",10)==(2,5)
    assert byte_range("bytes=-3",10)==(7,9)
    assert byte_range("bytes=8-",10)==(8,9)


if __name__ == "__main__":
    test()
