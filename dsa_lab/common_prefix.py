"""Shrink a candidate prefix until it matches every input word."""

def common_prefix(words):
    if not words:
        return ""
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
    return prefix


def test():
    assert common_prefix(["flower","flow","flight"]) == "fl"
    assert common_prefix(["a","b"]) == ""
    assert common_prefix([])==""


if __name__ == "__main__":
    test()
