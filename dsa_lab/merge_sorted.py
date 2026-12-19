"""Merge sorted lists in linear time."""

def merge_sorted(left, right):
    i = j = 0
    result = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


def test():
    assert merge_sorted([1,3,3],[2,3,4]) == [1,2,3,3,3,4]
    assert merge_sorted([], [1]) == [1]


if __name__ == "__main__":
    test()
