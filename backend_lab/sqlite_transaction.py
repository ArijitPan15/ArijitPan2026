"""Perform related database operations in one transaction."""

import sqlite3

def transfer(connection, source, target, amount):
    """Move integer units only when both accounts exist and funds suffice.

    >>> with sqlite3.connect(":memory:") as connection:
    ...     _ = connection.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance INTEGER)")
    ...     _ = connection.executemany("INSERT INTO accounts VALUES (?, ?)", [(1, 20), (2, 5)])
    ...     transfer(connection, 1, 2, 7)
    ...     print(connection.execute("SELECT balance FROM accounts ORDER BY id").fetchall())
    [(13,), (12,)]
    """
    if amount <= 0 or source == target:
        raise ValueError("invalid transfer")
    with connection:
        debit = connection.execute("UPDATE accounts SET balance=balance-? WHERE id=? AND balance>=?", (amount, source, amount))
        if debit.rowcount != 1:
            raise ValueError("source missing or insufficient funds")
        credit = connection.execute("UPDATE accounts SET balance=balance+? WHERE id=?", (amount, target))
        if credit.rowcount != 1:
            raise ValueError("target missing")


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
