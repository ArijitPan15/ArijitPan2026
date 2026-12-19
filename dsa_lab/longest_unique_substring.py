"""Find the length of the longest window containing no repeated character."""

def longest_unique(text):
    start = best = 0
    last = {}
    for end, char in enumerate(text):
        start = max(start, last.get(char, -1) + 1)
        last[char] = end
        best = max(best, end - start + 1)
    return best


def test():
    assert longest_unique("abba") == 2
    assert longest_unique("abcabcbb") == 3
    assert longest_unique("") == 0


if __name__ == "__main__":
    test()
