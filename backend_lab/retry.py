"""Retry a transient operation without retrying arbitrary failures."""

def retry(operation, exceptions, attempts, wait, delay=0.1):
    """Retry specified exceptions; wait is an injected sleep function.

    >>> remaining = [1, 0]
    >>> pauses = []
    >>> def operation():
    ...     if remaining.pop(0):
    ...         raise TimeoutError()
    ...     return "ok"
    >>> retry(operation, (TimeoutError,), 3, pauses.append)
    'ok'
    >>> pauses
    [0.1]
    """
    if attempts < 1 or delay < 0:
        raise ValueError("invalid retry settings")
    for index in range(attempts):
        try:
            return operation()
        except exceptions:
            if index == attempts - 1:
                raise
            wait(delay * 2 ** index)


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
