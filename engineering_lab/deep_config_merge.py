"""Merge nested config dictionaries without modifying either input."""

from copy import deepcopy

def merge_config(base,override):
    merged=deepcopy(base)
    for key,value in override.items():
        if isinstance(value,dict) and isinstance(merged.get(key),dict):
            merged[key]=merge_config(merged[key],value)
        else:
            merged[key]=deepcopy(value)
    return merged


def test():
    assert merge_config({"db":{"host":"local","port":5432}},{"db":{"port":5433}})=={"db":{"host":"local","port":5433}}


if __name__ == "__main__":
    test()
