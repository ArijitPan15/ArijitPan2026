"""Use a unique key to update or insert SQLite records."""

import sqlite3

def save_setting(connection, name, value):
    """Save a setting to a table with a unique name column.

    >>> with sqlite3.connect(":memory:") as connection:
    ...     _ = connection.execute("CREATE TABLE settings (name TEXT PRIMARY KEY, value TEXT)")
    ...     save_setting(connection, "theme", "light")
    ...     save_setting(connection, "theme", "dark")
    ...     print(connection.execute("SELECT * FROM settings").fetchall())
    [('theme', 'dark')]
    """
    with connection:
        connection.execute(
            "INSERT INTO settings (name, value) VALUES (?, ?) "
            "ON CONFLICT(name) DO UPDATE SET value=excluded.value", (name, value))


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
