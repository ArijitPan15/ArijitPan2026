"""Encode a single URL path segment rather than trusting embedded separators."""

from urllib.parse import quote,unquote

def path_segment(value):
    return quote(value,safe="")


def test():
    assert path_segment("folder/a b")=="folder%2Fa%20b"
    assert unquote(path_segment("café"))=="café"


if __name__ == "__main__":
    test()
