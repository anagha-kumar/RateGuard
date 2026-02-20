import asyncio
import httpx

URL = "http://127.0.0.1:8000/limited"

async def send_request(i):
    async with httpx.AsyncClient() as client:
        response = await client.get(URL)
        print(f"Request {i}: {response.status_code}")

async def main():
    tasks = [send_request(i) for i in range(20)]
    await asyncio.gather(*tasks)

asyncio.run(main())