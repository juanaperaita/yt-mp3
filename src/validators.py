from urllib.parse import urlparse


def is_valid_youtube_url(url: str) -> bool:
    if not url or not url.strip():
        return False

    try:
        parsed = urlparse(url.strip())
        domain = parsed.netloc.lower()

        valid_domains = {
            "youtube.com",
            "www.youtube.com",
            "m.youtube.com",
            "youtu.be",
            "www.youtu.be",
        }

        return domain in valid_domains
    except Exception:  # noqa: BLE001
        return False
