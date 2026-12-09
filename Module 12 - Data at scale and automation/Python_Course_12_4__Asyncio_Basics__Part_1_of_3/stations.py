# httpx = asking many web pages at once
import asyncio
import httpx

URL = "https://api.tfl.gov.uk/BikePoint/BikePoints_"


async def get_station(client, number):
    """Ask one station page for its bikes."""
    page = await client.get(URL + str(number))
    data = page.json()
    info = {}
    for p in data["additionalProperties"]:
        info[p["key"]] = p["value"]
    name = data["commonName"]
    return name, info["NbBikes"]


async def main(ask=get_station):
    """Ask twelve stations at once."""
    async with httpx.AsyncClient(timeout=10) as client:
        jobs = []
        for n in range(1, 13):
            jobs.append(ask(client, n))
        rows = await asyncio.gather(*jobs)
    for name, bikes in rows:
        print(bikes, name)


if __name__ == "__main__":
    asyncio.run(main())
