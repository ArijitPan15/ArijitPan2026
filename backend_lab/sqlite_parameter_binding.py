"""Use parameter binding for data values in a SQLite query."""

import sqlite3

def lookup_user(connection, username):
    """Return rows with exactly the requested username.

    >>> with sqlite3.connect(":memory:") as connection:
    ...     _ = connection.execute("CREATE TABLE users (username TEXT)")
    ...     _ = connection.executemany("INSERT INTO users VALUES (?)", [("alice",), ("bob",)])
    ...     print(lookup_user(connection, "alice"))
    ...     print(lookup_user(connection, "' OR 1=1 --"))
    [('alice',)]
    []
    """
    return connection.execute("SELECT username FROM users WHERE username = ?", (username,)).fetchall()


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
