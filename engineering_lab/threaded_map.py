"""Use a fixed worker pool while preserving input-result order."""

from concurrent.futures import ThreadPoolExecutor

def threaded_map(function,values,workers):
    if workers<1:
        raise ValueError("workers must be positive")
    with ThreadPoolExecutor(max_workers=workers) as executor:
        return list(executor.map(function,values))


def test():
    assert threaded_map(lambda value:value*2,[1,2,3],2)==[2,4,6]
    assert threaded_map(str,[],1)==[]


if __name__ == "__main__":
    test()
