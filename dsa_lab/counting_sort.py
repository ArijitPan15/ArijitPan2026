"""Sort integers with a bounded range by counting occurrences."""

def counting_sort(values, max_span=100000):
    if not values:
        return []
    minimum, maximum=min(values),max(values)
    if maximum-minimum+1>max_span:
        raise ValueError("range too large")
    counts=[0]*(maximum-minimum+1)
    for value in values:
        counts[value-minimum]+=1
    return [index+minimum for index,count in enumerate(counts) for _ in range(count)]


def test():
    assert counting_sort([3,-2,1,-2])==[-2,-2,1,3]
    assert counting_sort([])==[]


if __name__ == "__main__":
    test()
