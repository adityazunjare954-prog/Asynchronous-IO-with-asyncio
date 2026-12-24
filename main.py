import asyncio
import json
from pathlib import Path

from app.config import API_URLS
from app.async_downloader import download_all


async def main():
    print("=" * 50)
    print("HOSPITAL APPOINTMENT BOOKING")
    print("ASYNC API RESOURCE DOWNLOADER")
    print("=" * 50)

    print("\nStarting asynchronous downloads...\n")

    results = await download_all(API_URLS)

    successful = 0
    failed = 0

    for result in results:
        if result["success"]:
            successful += 1
            print(f"[SUCCESS] {result['url']}")
        else:
            failed += 1
            print(
                f"[FAILED] {result['url']}: "
                f"{result['error']}"
            )

    report = {
        "total_requests": len(results),
        "successful": successful,
        "failed": failed,
        "results": results
    }

    Path("reports").mkdir(exist_ok=True)

    with open(
        "reports/download_report.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(report, file, indent=4)

    print("\nDownloads completed!")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print("Report saved in reports/download_report.json")


if __name__ == "__main__":
    asyncio.run(main())