"""Read a typed CSV dataset without loading an intermediate dataframe."""

import csv
from io import StringIO

def import_products(text):
    r"""Parse a small CSV string containing names and integer stock.

    >>> import_products("name,stock\nPen,12\nBook,0\n")
    [{'name': 'Pen', 'stock': 12}, {'name': 'Book', 'stock': 0}]
    >>> import_products("name,stock\nPen,-1\n")
    Traceback (most recent call last):
    ...
    ValueError: invalid product at row 2
    """
    reader = csv.DictReader(StringIO(text))
    if reader.fieldnames != ["name", "stock"]:
        raise ValueError("expected name,stock header")
    result = []
    for line, row in enumerate(reader, 2):
        try:
            name = row["name"].strip()
            stock = int(row["stock"])
            if not name or stock < 0 or None in row:
                raise ValueError
        except (TypeError, ValueError, AttributeError):
            raise ValueError(f"invalid product at row {line}") from None
        result.append({"name": name, "stock": stock})
    return result


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
