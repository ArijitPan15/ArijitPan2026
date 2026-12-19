"""Detect concurrent record changes through an explicit version number."""

import sqlite3

def save_item(connection, item_id, name, expected_version):
    """Return False when the stored version no longer matches.

    >>> with sqlite3.connect(":memory:") as connection:
    ...     _ = connection.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT, version INTEGER)")
    ...     _ = connection.execute("INSERT INTO items VALUES (1, 'old', 1)")
    ...     print(save_item(connection, 1, "new", 1))
    ...     print(save_item(connection, 1, "stale", 1))
    True
    False
    """
    with connection:
        cursor = connection.execute(
            "UPDATE items SET name=?, version=version+1 WHERE id=? AND version=?",
            (name, item_id, expected_version))
        return cursor.rowcount == 1


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
