"""Demonstrate bounded producer-consumer buffering with asynchronous tasks."""

import asyncio

async def pipeline(values):
    stop=object()
    queue=asyncio.Queue(maxsize=2)
    output=[]
    async def produce():
        for value in values:
            await queue.put(value)
        await queue.put(stop)
    async def consume():
        while True:
            value=await queue.get()
            try:
                if value is stop:
                    return
                output.append(value*2)
            finally:
                queue.task_done()
    await asyncio.gather(produce(),consume())
    await queue.join()
    return output


def test():
    assert asyncio.run(pipeline([1,2,3,4]))==[2,4,6,8]
    assert asyncio.run(pipeline([]))==[]


if __name__ == "__main__":
    test()
