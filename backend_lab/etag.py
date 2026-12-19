"""Compute a content-based HTTP entity tag for response caching examples."""

from hashlib import sha256

def etag(body):
    """Return a quoted, strong content fingerprint for bytes.

    >>> etag(b"hello") == etag(b"hello")
    True
    >>> etag(b"hello") == etag(b"HELLO")
    False
    >>> len(etag(b"hello"))
    66
    """
    return '"' + sha256(body).hexdigest() + '"'


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
