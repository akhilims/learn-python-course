# polite = a limit on pages per second
import asyncio
from aiolimiter import AsyncLimiter
from stations import get_station, main

limit = AsyncLimiter(5, 1)


async def polite(client, number):
    """One station, at most five a second."""
    async with limit:
        return await get_station(client, number)

if __name__ == "__main__":
    asyncio.run(main(polite))
