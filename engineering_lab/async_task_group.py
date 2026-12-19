"""Group related concurrent operations using structured concurrency."""

import asyncio

async def collect(tasks):
    async with asyncio.TaskGroup() as group:
        handles=[group.create_task(task()) for task in tasks]
    return [handle.result() for handle in handles]

async def first():
    return 1

async def second():
    await asyncio.sleep(0)
    return 2


def test():
    assert asyncio.run(collect([first,second]))==[1,2]
    assert asyncio.run(collect([]))==[]


if __name__ == "__main__":
    test()
