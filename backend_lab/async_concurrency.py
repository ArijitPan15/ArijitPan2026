"""Bound asynchronous work using a semaphore."""

import asyncio

async def map_limited(items, operation, limit):
    """Run async operations with a concurrency limit and ordered results.

    >>> async def double(value):
    ...     await asyncio.sleep(0)
    ...     return 2 * value
    >>> asyncio.run(map_limited([1, 2, 3], double, 2))
    [2, 4, 6]
    """
    if limit < 1:
        raise ValueError("limit must be positive")
    semaphore = asyncio.Semaphore(limit)
    async def run(item):
        async with semaphore:
            return await operation(item)
    return await asyncio.gather(*(run(item) for item in items))


if __name__ == "__main__":
    import doctest
    doctest.testmod(raise_on_error=True)
