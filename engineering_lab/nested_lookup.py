"""Look up a tuple path without confusing missing keys with explicit null values."""

def get_path(mapping,path,default=None):
    value=mapping
    for key in path:
        if not isinstance(value,dict) or key not in value:
            return default
        value=value[key]
    return value


def test():
    assert get_path({"a":{"b":None}},("a","b"),"missing") is None
    assert get_path({"a":{}},("a","b"),"missing")=="missing"


if __name__ == "__main__":
    test()
