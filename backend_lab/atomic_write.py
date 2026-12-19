"""Write small files atomically using a same-directory temporary file."""

import os
import tempfile
from pathlib import Path

def atomic_write(path, data):
    """Replace a file only after its new byte contents have been written.

    >>> with tempfile.TemporaryDirectory() as root:
    ...     path = Path(root) / "data.txt"
    ...     atomic_write(path, b"one")
    ...     atomic_write(path, b"two")
    ...     print(path.read_bytes())
    b'two'
    """
    path = Path(path)
    fd, temp = tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
