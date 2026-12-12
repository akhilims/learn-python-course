# fetch = today's rows, asked politely
import asyncio
import httpx
from polite import polite


async def ask_all(numbers):
    """Each station's name and bikes."""
    client = httpx.AsyncClient(timeout=10)
    async with client:
        jobs = []
        for n in numbers:
            jobs.append(polite(client, n))
        return await asyncio.gather(*jobs)


def fetch(numbers):
    """Today's rows (uses ask_all)."""
    return asyncio.run(ask_all(numbers))


if __name__ == "__main__":
    rows = fetch(range(1, 13))
    print(len(rows), rows[0])
