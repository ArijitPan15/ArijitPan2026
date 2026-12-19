"""Sort a copy by inserting each item into the sorted prefix."""

def insertion_sort(values):
    result = list(values)
    for i in range(1,len(result)):
        value = result[i]
        j=i-1
        while j>=0 and result[j]>value:
            result[j+1]=result[j]
            j-=1
        result[j+1]=value
    return result


def test():
    assert insertion_sort([3,-1,2,2]) == [-1,2,2,3]
    assert insertion_sort([])==[]


if __name__ == "__main__":
    test()
