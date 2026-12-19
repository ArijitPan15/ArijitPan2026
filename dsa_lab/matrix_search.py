"""Binary-search a rectangular matrix sorted in row-major order."""

def matrix_search(matrix, target):
    if not matrix or not matrix[0]:
        return False
    columns = len(matrix[0])
    if any(len(row) != columns for row in matrix):
        raise ValueError("matrix must be rectangular")
    low, high = 0, len(matrix)*columns-1
    while low <= high:
        mid = (low+high)//2
        value = matrix[mid//columns][mid%columns]
        if value == target:
            return True
        if value < target:
            low = mid+1
        else:
            high = mid-1
    return False


def test():
    assert matrix_search([[1,3],[5,7]],5)
    assert not matrix_search([[1,3],[5,7]],6)
    assert not matrix_search([],1)


if __name__ == "__main__":
    test()
