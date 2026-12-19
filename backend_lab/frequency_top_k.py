"""Find the most common tokens with deterministic tie breaking."""

from collections import Counter

def top_k(tokens, k):
    """Return sorted (token, count) pairs for string tokens.

    >>> top_k(["b", "b", "a", "a", "c"], 2)
    [('a', 2), ('b', 2)]
    >>> top_k([], 1)
    []
    """
    if k < 0:
        raise ValueError("k must be nonnegative")
    return sorted(Counter(tokens).items(), key=lambda pair: (-pair[1], pair[0]))[:k]


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
