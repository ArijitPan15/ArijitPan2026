"""Serialize JSON-compatible mappings with stable ordering and no NaN extensions."""

import json

def canonical_json(value):
    return json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)


def test():
    assert canonical_json({"b":2,"a":1})=='{"a":1,"b":2}'
    assert canonical_json({"word":"café"})=='{"word":"café"}'


if __name__ == "__main__":
    test()
