import pytest

from app.security import validate_url
from app.async_downloader import download_all


def test_valid_url():
    assert validate_url(
        "https://jsonplaceholder.typicode.com/users"
    )


def test_invalid_http_url():
    assert not validate_url(
        "http://jsonplaceholder.typicode.com/users"
    )


def test_untrusted_host():
    assert not validate_url(
        "https://example.com/users"
    )


def test_invalid_scheme():
    assert not validate_url(
        "ftp://jsonplaceholder.typicode.com/users"
    )


@pytest.mark.asyncio
async def test_download_all():
    results = await download_all([
        "https://jsonplaceholder.typicode.com/users"
    ])

    assert len(results) == 1
    assert results[0]["success"] is True


@pytest.mark.asyncio
async def test_unsafe_url_rejected():
    results = await download_all([
        "https://example.com"
    ])

    assert results[0]["success"] is False
    assert results[0]["error"] == "Unsafe URL"