# async = waiting for many things at once
import asyncio
import time

async def get_page(number):
    """Wait a second, like a slow server."""
    await asyncio.sleep(1)


async def one_by_one():
    """Get three pages one by one."""
    start = time.time()
    for number in (1, 2, 3):
        await get_page(number)
    print("one by one", round(time.time() - start))

# asyncio.run(one_by_one())


async def all_at_once():
    """All at once (uses get_page)."""
    start = time.time()
    one = get_page(1)
    two = get_page(2)
    three = get_page(3)
    await asyncio.gather(one, two, three)
    print("all at once", round(time.time() - start))

asyncio.run(all_at_once())
