from urllib.parse import urlparse


ALLOWED_HOSTS = {
    "jsonplaceholder.typicode.com"
}


def validate_url(url):
    try:
        parsed = urlparse(url)

        return (
            parsed.scheme == "https"
            and parsed.hostname in ALLOWED_HOSTS
            and parsed.port in (None, 443)
            and not parsed.username
            and not parsed.password
        )

    except ValueError:
        return False