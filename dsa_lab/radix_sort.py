"""Sort nonnegative integers using stable base-10 digit passes."""

def radix_sort(values):
    result=list(values)
    if any(value<0 for value in result):
        raise ValueError("expected nonnegative integers")
    largest=max(result,default=0)
    place=1
    while place<=largest:
        bins=[[] for _ in range(10)]
        for value in result:
            bins[(value//place)%10].append(value)
        result=[value for bucket in bins for value in bucket]
        place*=10
    return result


def test():
    assert radix_sort([170,45,75,90,802,24,2,66])==[2,24,45,66,75,90,170,802]
    assert radix_sort([])==[]


if __name__ == "__main__":
    test()
