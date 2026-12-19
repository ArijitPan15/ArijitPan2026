"""Count ordered step sequences of size one or two."""

def stairs(n):
    if n<0:
        raise ValueError("negative steps")
    a,b=1,1
    for _ in range(n):
        a,b=b,a+b
    return a


def test():
    assert stairs(5)==8
    assert stairs(0)==1


if __name__ == "__main__":
    test()
