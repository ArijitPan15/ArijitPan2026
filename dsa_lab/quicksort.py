"""Use three-way partitioning to handle duplicate pivot values."""

def quicksort(values):
    if len(values)<2:
        return list(values)
    pivot=values[len(values)//2]
    return quicksort([x for x in values if x<pivot])+[x for x in values if x==pivot]+quicksort([x for x in values if x>pivot])


def test():
    assert quicksort([2,1,3,2])==[1,2,2,3]
    assert quicksort([2,2])==[2,2]


if __name__ == "__main__":
    test()
