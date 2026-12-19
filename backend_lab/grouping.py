"""Group records by a chosen key while retaining all matching rows."""

from collections import defaultdict

def group_by(records, key):
    """Organize records by the value returned from key.

    >>> group_by(["ape", "ant", "bear"], lambda word: word[0])
    {'a': ['ape', 'ant'], 'b': ['bear']}
    >>> group_by([], len)
    {}
    """
    result = defaultdict(list)
    for record in records:
        result[key(record)].append(record)
    return dict(result)


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
