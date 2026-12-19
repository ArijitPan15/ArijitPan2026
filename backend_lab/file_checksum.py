"""Hash potentially large input files in bounded memory."""

from hashlib import sha256
from io import BytesIO

def checksum(stream, chunk_size=65536):
    """Return the SHA-256 digest of a binary stream.

    >>> checksum(BytesIO(b"abc"), 2)
    'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
    """
    if chunk_size < 1:
        raise ValueError("chunk_size must be positive")
    digest = sha256()
    while chunk := stream.read(chunk_size):
        digest.update(chunk)
    return digest.hexdigest()


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
