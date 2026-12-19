"""Binary-search a rotated sorted array with distinct values."""

def rotated_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high)//2
        if values[mid] == target:
            return mid
        if values[low] <= values[mid]:
            if values[low] <= target < values[mid]:
                high = mid - 1
            else:
                low = mid + 1
        elif values[mid] < target <= values[high]:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def test():
    assert rotated_search([4,5,6,7,0,1,2],0) == 4
    assert rotated_search([],1) == -1
    assert rotated_search([2,3,1],4) == -1


if __name__ == "__main__":
    test()
