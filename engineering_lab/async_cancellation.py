"""Cancel unfinished work and verify its finally block executes."""

import asyncio

async def cancel_demo():
    started=asyncio.Event()
    finished=[]
    async def background():
        try:
            started.set()
            await asyncio.Event().wait()
        finally:
            finished.append("cleaned")
    task=asyncio.create_task(background())
    await started.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    return finished


def test():
    assert asyncio.run(cancel_demo())==["cleaned"]


if __name__ == "__main__":
    test()
