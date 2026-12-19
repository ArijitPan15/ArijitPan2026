"""Validate a JSON request body with a narrow explicit schema."""

import json

def parse_task(body):
    """Return a normalized task or raise ValueError.

    >>> parse_task('{"title": "  Read docs  ", "done": false}')
    {'title': 'Read docs', 'done': False}
    >>> parse_task('{"title": ""}')
    Traceback (most recent call last):
    ...
    ValueError: title must be nonempty
    """
    value = json.loads(body)
    if not isinstance(value, dict):
        raise ValueError("expected an object")
    title = value.get("title")
    done = value.get("done", False)
    if not isinstance(title, str) or not title.strip():
        raise ValueError("title must be nonempty")
    if not isinstance(done, bool):
        raise ValueError("done must be boolean")
    return {"title": title.strip(), "done": done}


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
