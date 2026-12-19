"""Use a deadline to cancel work that takes too long."""

import asyncio

async def with_timeout(operation, seconds):
    """Await an operation with a specified timeout.

    >>> async def quick():
    ...     return 42
    >>> asyncio.run(with_timeout(quick, 1))
    42
    >>> async def slow():
    ...     await asyncio.sleep(1)
    >>> try:
    ...     asyncio.run(with_timeout(slow, 0.001))
    ... except TimeoutError:
    ...     print("timed out")
    timed out
    """
    if seconds <= 0:
        raise ValueError("seconds must be positive")
    return await asyncio.wait_for(operation(), timeout=seconds)


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
