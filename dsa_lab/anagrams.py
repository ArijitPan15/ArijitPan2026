"""Compare character frequencies rather than sorting both inputs."""

from collections import Counter

def are_anagrams(left, right):
    return Counter(left) == Counter(right)


def test():
    assert are_anagrams("listen", "silent")
    assert not are_anagrams("abb","aab")


if __name__ == "__main__":
    test()
