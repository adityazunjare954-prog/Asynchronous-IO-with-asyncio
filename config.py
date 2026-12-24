import os
from dotenv import load_dotenv

load_dotenv()

API_URLS = [
    "https://jsonplaceholder.typicode.com/users",
    "https://jsonplaceholder.typicode.com/posts",
    "https://jsonplaceholder.typicode.com/comments"
]

MAX_CONCURRENT_DOWNLOADS = int(
    os.getenv("MAX_CONCURRENT_DOWNLOADS", "3")
)

REQUEST_TIMEOUT = int(
    os.getenv("REQUEST_TIMEOUT", "10")
)

if not 1 <= MAX_CONCURRENT_DOWNLOADS <= 10:
    raise ValueError("Concurrency must be between 1 and 10")

if not 1 <= REQUEST_TIMEOUT <= 60:
    raise ValueError("Timeout must be between 1 and 60 seconds")