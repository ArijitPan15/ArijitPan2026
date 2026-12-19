"""Find a strict majority using Boyer-Moore and verify the candidate."""

def majority(values):
    candidate = None
    votes = 0
    for value in values:
        if votes == 0:
            candidate = value
        votes += 1 if value == candidate else -1
    return candidate if sum(value == candidate for value in values) > len(values)//2 else None


def test():
    assert majority([2,2,1,2]) == 2
    assert majority([1,2,3]) is None
    assert majority([]) is None


if __name__ == "__main__":
    test()
