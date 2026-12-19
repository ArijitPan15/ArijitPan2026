"""Divide, sort and merge for stable O(n log n) sorting."""

def merge_sort(values):
    if len(values)<=1:
        return list(values)
    middle=len(values)//2
    a,b=merge_sort(values[:middle]),merge_sort(values[middle:])
    i=j=0
    output=[]
    while i<len(a) and j<len(b):
        if a[i]<=b[j]:
            output.append(a[i]); i+=1
        else:
            output.append(b[j]); j+=1
    return output+a[i:]+b[j:]


def test():
    assert merge_sort([5,1,4,1,-2]) == [-2,1,1,4,5]
    assert merge_sort([])==[]


if __name__ == "__main__":
    test()
