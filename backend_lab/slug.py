"""Normalize labels to simple ASCII URL slugs."""

import re
import unicodedata

def slugify(text):
    """Return a lowercase ASCII slug, possibly empty.

    >>> slugify("  Café & Python 3 ")
    'cafe-python-3'
    >>> slugify("!!!")
    ''
    """
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
