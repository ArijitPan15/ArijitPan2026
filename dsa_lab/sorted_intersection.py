"""Return multiset intersection of two sorted lists."""

def intersect(left, right):
    i = j = 0
    result = []
    while i < len(left) and j < len(right):
        if left[i] == right[j]:
            result.append(left[i]); i += 1; j += 1
        elif left[i] < right[j]:
            i += 1
        else:
            j += 1
    return result


def test():
    assert intersect([1,2,2,4],[2,2,2,3]) == [2,2]
    assert intersect([], [1]) == []


if __name__ == "__main__":
    test()
