import asyncio
import aiohttp

from app.security import validate_url
from app.config import (
    MAX_CONCURRENT_DOWNLOADS,
    REQUEST_TIMEOUT
)


async def download_resource(session, url, semaphore):
    if not validate_url(url):
        return {
            "url": url,
            "success": False,
            "error": "Unsafe URL"
        }

    async with semaphore:
        try:
            async with session.get(url) as response:
                response.raise_for_status()

                content_type = response.headers.get(
                    "Content-Type", ""
                )

                if "application/json" not in content_type:
                    raise ValueError("Unexpected response type")

                data = await response.json()

                return {
                    "url": url,
                    "success": True,
                    "data": data
                }

        except asyncio.TimeoutError:
            return {
                "url": url,
                "success": False,
                "error": "Request timed out"
            }

        except (aiohttp.ClientError, ValueError) as error:
            return {
                "url": url,
                "success": False,
                "error": str(error)
            }


async def download_all(urls):
    semaphore = asyncio.Semaphore(
        MAX_CONCURRENT_DOWNLOADS
    )

    timeout = aiohttp.ClientTimeout(
        total=REQUEST_TIMEOUT
    )

    connector = aiohttp.TCPConnector(
        limit=MAX_CONCURRENT_DOWNLOADS
    )

    async with aiohttp.ClientSession(
        timeout=timeout,
        connector=connector
    ) as session:

        tasks = [
            download_resource(session, url, semaphore)
            for url in urls
        ]

        return await asyncio.gather(*tasks)