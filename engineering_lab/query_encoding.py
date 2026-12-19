"""Construct a URL-encoded query from repeated and Unicode values."""

from urllib.parse import urlencode,parse_qs

def query_string(parameters):
    return urlencode(parameters,doseq=True)


def test():
    assert query_string({"q":"a b","tag":["x","y"]})=="q=a+b&tag=x&tag=y"
    assert parse_qs(query_string({"q":"café"}))=={"q":["café"]}


if __name__ == "__main__":
    test()
