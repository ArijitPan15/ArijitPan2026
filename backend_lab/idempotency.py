"""Cache a result by request key and detect conflicting key reuse."""

class IdempotencyStore:
    """An educational in-memory, single-threaded example.

    >>> store = IdempotencyStore()
    >>> store.execute("a", "payload", lambda: 10)
    10
    >>> store.execute("a", "payload", lambda: 99)
    10
    >>> store.execute("a", "different", lambda: 99)
    Traceback (most recent call last):
    ...
    ValueError: idempotency key conflict
    """
    def __init__(self):
        self.results = {}

    def execute(self, key, fingerprint, operation):
        if key in self.results:
            saved_fingerprint, result = self.results[key]
            if saved_fingerprint != fingerprint:
                raise ValueError("idempotency key conflict")
            return result
        result = operation()
        self.results[key] = (fingerprint, result)
        return result


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
