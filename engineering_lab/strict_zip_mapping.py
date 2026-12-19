"""Build an index from exactly paired, unique keys and values."""

def build_index(keys,values):
    index={}
    for key,value in zip(keys,values,strict=True):
        if key in index:
            raise ValueError("duplicate key")
        index[key]=value
    return index

def rejects():
    try:
        build_index([1,2],["a"])
    except ValueError:
        return True
    return False


def test():
    assert build_index([1,2],["a","b"])=={1:"a",2:"b"}
    assert rejects()


if __name__ == "__main__":
    test()
