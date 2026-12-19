"""Stream line-delimited JSON records with useful line-numbered errors."""

import json

def read_ndjson(lines):
    """Yield one decoded object per nonempty line.

    >>> list(read_ndjson(['{"id":1}', '', '{"id":2}']))
    [{'id': 1}, {'id': 2}]
    >>> list(read_ndjson(['oops']))
    Traceback (most recent call last):
    ...
    ValueError: invalid JSON on line 1
    """
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            raise ValueError(f"invalid JSON on line {number}") from None
        if not isinstance(value, dict):
            raise ValueError(f"expected object on line {number}")
        yield value


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
